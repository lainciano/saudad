# saudad: documento de design

**Status:** aprovado em 2026-11-17 · **Data:** 2026-11-17 · **Autor do projeto:** Luciano Rodrigues (lain)
**Destino após aprovação:** `~/Documentos/Code/saudad/docs/superpowers/specs/2026-11-17-saudad-design.md`
**Pesquisa e mockups:** https://claude.ai/artifact/68gLkvEqKFX7g1gpLrsqgR (privado)

## 1. Intenção

O saudad é um tema de ícones em pixel art, desenhado do zero, com a estética do Windows XP (Luna). É feito por nostalgia e por gosto por pixel art e "bits". Ele substitui os ícones do sistema inteiro do Luciano (launcher SUPER+R, notificações, bandeja, pills da barra, Control Center, painéis, Ajustes do grootshell, apps GTK e Qt) e será publicado no GitHub como tema freedesktop instalável em qualquer distro.

O critério de sucesso: o desktop do Luciano fica 100% em pixel art Luna nos lugares que o tema alcança, e qualquer pessoa instala o tema público com um comando e recebe um conjunto coerente, sem ícones borrados.

## 2. Objetivos, não-objetivos e anti-objetivos

**Objetivos**
- Um tema freedesktop válido (`index.theme`, diretórios `Fixed`), compatível com GTK 3/4, Qt 5/6 (qt5ct/qt6ct), KDE e Quickshell.
- Arte 100% original, sob licença livre, publicável.
- Duas camadas no mesmo tema: a colorida (apps, pastas, tipos de arquivo, dispositivos, status) e a `-symbolic` (glifos de interface de 1 bit).
- Os glifos do grootshell são redesenhados com nomes freedesktop, para que um único desenho sirva à pill, à bandeja e aos apps.
- Um pacote pessoal separado, não publicado, com logos de jogos e de marcas.

**Não-objetivos**
- Mudar a interface *dentro* dos apps (barra do Firefox, UI do Spotify, Electron).
- Cursor, tema GTK/Qt de janelas, papel de parede, som.
- Suporte bonito a escala fracionária (125%, 150%). O tema só garante escala inteira.
- Cobrir 100% dos apps já na primeira release.

**Anti-objetivos** (falha mesmo que "funcione")
- Qualquer pixel decalcado ou derivado da arte da Microsoft (Luna, XP, 7) ou de outros temas, inclusive dos temas `Windows-XP-3.1`, `SE98C` e `Memphis98` que estão instalados.
- Ícones borrados por escala não inteira ou por tamanho faltando.
- Logos de marca e jogos no repositório público.
- Qualquer alteração no grootshell ou nos dotfiles sem aprovação explícita do Luciano e fora da janela combinada com a sessão Tahoe.

## 3. Restrições

- **Monitores do Luciano:** DP-1 1920×1080 e HDMI-A-1 1366×768, ambos em escala 1.
- **Busca de ícones** (Icon Theme Spec 0.13): a busca para no primeiro tema que tem o nome, escolhendo o tamanho mais próximo. Por isso todo ícone precisa da escada completa de tamanhos, senão é ampliado com suavização e borra.
- **No grootshell hoje:**
  - `shell.qml` tem `//@ pragma IconTheme Papirus-Dark`, que define os ícones de apps no launcher, switcher, workspaces, bandeja e notificações.
  - `components/Icon.qml` é um `Text` com Material Symbols Rounded (53 usos, cerca de 105 nomes de glifo).
  - Tamanhos atuais: `font.size` sm=16, md=19, lg=24, xl=32, xxl=46; `trayIconSize`=28.
- **No sistema:**
  - GTK usa `WhiteSur-dark` (gsettings e settings.ini); Qt usa `Papirus-Dark` (qt5ct/qt6ct).
  - 226 apps visíveis, 212 nomes de ícone. 16 deles usam `Icon=` com caminho absoluto e 29 são jogos.
  - Bandeja: KDE Connect, nm-applet, blueman e Spotify pedem nomes; o Claude manda um pixmap.
- **Concorrência:** outra sessão (Tahoe/vidro/Ajustes) edita o grootshell. Nada no shell muda até ela terminar e o Luciano aprovar.
- **Publicação:** nada de push, release ou pacote sem autorização explícita, nem credenciais em arquivo algum.

## 4. Abordagens consideradas

| Direção | O que é | Troca |
|---|---|---|
| **Luna Pixel** ✅ escolhida | XP fiel: saturada, quente, contorno escurecido da própria cor, luz de cima à esquerda | A mais nostálgica. Contrasta com o vidro como "adesivo", o que o Luciano aceitou |
| Aero Bits | Win7: faixa de brilho, pixels de vidro semitransparentes | Conversa melhor com o vidro Tahoe, mas a nostalgia é menos XP |
| 16 Cores | Paleta própria de 16 cores com pontilhado | Mais "jogo 16 bits", mas é a que mais briga com o vidro e se distancia do XP |

Também considerei pills monocromáticas (seguindo o tema claro/escuro); o Luciano escolheu **coloridas**, como a bandeja do XP. A camada `-symbolic` continua existindo, porque o GTK e os apps a pedem, mas o grootshell usará a colorida nas pills.

Formato-fonte: SVG e `.aseprite` como fonte única foram descartados a favor de PNG indexado por tamanho (seção 7).

## 5. Decisões tomadas pelo Luciano

1. Direção **Luna Pixel**.
2. Pills da barra **coloridas**.
3. Escala 1×: na barra, os ícones têm **16px**.
4. **Dois pacotes:** `saudad` (público) e um pacote pessoal (não publicado) com jogos e logos de marca. O pessoal herda o público.
5. Nome **saudad**: livre no AUR e no COPR; no GitHub só há dois repositórios pessoais vazios com esse nome.
6. **Quem desenha é o Claude** (decidido em 2026-11-17, revertendo a escolha anterior). Toda a arte é desenhada pelo Claude, seguindo este guia de estilo. O Luciano é o diretor de arte:
   - aprova cada lote pela folha de contato e pela visão em tamanho real;
   - pode corrigir qualquer ícone no Aseprite; a correção dele volta para a fonte (seção 7).
   - "Pronto" em cada fase passa a significar ícones desenhados, validados pelo lint e aprovados por ele.
   - Os 5 ícones de prova da Fase 0 também são desenhados pelo Claude.
   - **Ressalva de licença:** em vários países (EUA, por exemplo), arte gerada por IA sem contribuição humana substancial pode não ter proteção de direito autoral. A CC BY-SA continua sendo a licença declarada, mas pode valer menos onde não há direito autoral a licenciar. As correções e a direção do Luciano fortalecem a autoria humana. Isto não é aconselhamento jurídico.

## 6. Linguagem visual (guia de estilo)

### 6.1 Tamanhos
- Desenhados à mão: **16, 24, 32, 48**.
- Gerados por ampliação inteira (vizinho mais próximo): **64** (32×2), **96** (48×2), **128** (32×4), **256** (32×8).
- HiDPI: diretórios `@2` (`Scale=2`) gerados por 2× dos desenhos de 16/24/32/48.
- Simbólicos: **16 e 24**, desenhados à mão.
- *Chamada minha:* o 22 (que alguns painéis pedem) não é desenhado. O 24 fica num diretório `Threshold` que cobre 22, e o 16 cobre 16-18. Verificar na Fase 0 se o Qt ou o KDE reduzem o 24 para 22 com suavização; se sim, desenhar o 22.

### 6.2 Grade e área útil

| Tamanho | Área máxima da silhueta | Margem |
|---|---|---|
| 16 | 14×14 | 1 px |
| 24 | 20×20 | 2 px |
| 32 | 28×28 | 2 px |
| 48 | 42×42 | 3 px |

- Formas quadradas (janela, pasta) e redondas (globo, engrenagem) ocupam a mesma largura máxima.
- Ícones de app têm silhueta própria (como no XP), sem "placa" comum.

### 6.3 Luz, sombreamento e contorno
- A luz vem de cima à esquerda.
- Cada cor tem uma rampa de **3 tons** (claro, médio, escuro), mais o branco de brilho e uma cor de contorno.
- **Contorno de 1px** em todos os tamanhos coloridos, feito com o tom mais escuro da própria cor (nunca preto puro). Detalhes internos não levam contorno, só troca de tom.
- Sem anti-aliasing. Curvas em degraus regulares, sem pixels soltos.
- Sombra projetada apenas a partir de 32: 1px, cor de sombra da paleta, deslocada para baixo e à direita.
- Ícones coloridos são opacos. Alfa parcial é proibido, exceto nos pixels de sombra (alfa fixo da paleta).

### 6.4 Paleta
- Paleta **fechada**, com no máximo **32 cores** mais o transparente, versionada em `palette/saudad.gpl` e `palette/saudad.hex`.
- Ponto de partida: as rampas "Luna" do mockup (amarelo-pasta, azul, verde, cinza-quente, vermelho, dourado, tinta).
- A paleta final é desenhada na Fase 0 e congelada antes de qualquer ícone de produção.
- Mudar a paleta depois é uma mudança grande: exige uma issue própria e pode exigir redesenho.

### 6.5 Camada simbólica
- Simbólicos de 1 bit, uma cor só (`#bebebe` no arquivo, o cinza que o GTK recolore) e transparente.
- Saem em dois formatos: PNG (Qt e KDE) e SVG-de-retângulos com `shape-rendering="crispEdges"` (GTK recolore).
- Nomes freedesktop com o sufixo `-symbolic`.

## 7. Formato-fonte e pipeline

- **Fonte:** uma **grade de texto** por ícone por tamanho, em `src/<tamanho>/<contexto>/<nome>.txt`. Cada caractere é uma cor da paleta (como nos mockups). Chamada minha, porque quem desenha é o Claude:
  - o texto é o formato em que ele desenha com precisão;
  - o diff no git mostra pixel a pixel o que mudou;
  - o build gera os PNG.
- **Ida e volta com o Aseprite:**
  - `tools/grid2png.py` exporta um PNG indexado para o Luciano abrir no Aseprite;
  - `tools/png2grid.py` traz a correção dele de volta para a grade, recusando cores fora da paleta.
  - A grade é sempre a fonte da verdade.
- **Ferramentas:** Python 3 com Pillow. Nada de Inkscape ou ImageMagick no build.
- **`tools/lint.py`**, roda na CI e falha o build:
  - dimensão exata do arquivo igual ao diretório;
  - toda grade com as dimensões certas e só caracteres da paleta;
  - alfa parcial só nas cores de sombra;
  - simbólicos com uma cor só;
  - nomes `[a-z0-9.-_]+`;
  - escada completa: todo ícone colorido em 16/24/32/48, todo simbólico em 16/24;
  - aliases sem conflito nem alvo inexistente.
- **`tools/build.py`** gera `dist/saudad/`:
  - copia as fontes e gera 64/96/128/256 e `@2` por vizinho mais próximo;
  - gera o SVG-de-retângulos dos simbólicos;
  - cria symlinks relativos a partir de `aliases.toml`;
  - gera o `index.theme` a partir de `index.theme.in`, com a lista de diretórios calculada.
- **`tools/contact_sheet.py`:** folha de contato em PNG, no tamanho real e em 4×, para o README e para os PRs.
- **`aliases.toml`:** o nome canônico mapeia para a lista de nomes que apontam para ele. Exemplo: `"spotify" = ["com.spotify.Client", "spotify-client"]` e `"utilities-terminal" = ["org.gnome.Ptyxis", "kitty", "com.system76.CosmicTerm", "org.gnome.Terminal"]`. As fontes desses nomes são:
  - `Icon=` dos `.desktop`;
  - `StartupWMClass` e classe real da janela (para workspaces e switcher);
  - ids Flatpak;
  - `IconName` da bandeja.
- **Instalação:**
  - `install.sh [--user|--system]` copia para `~/.local/share/icons/saudad` ou `/usr/share/icons/saudad` e roda `gtk-update-icon-cache -f -t`;
  - `make install DESTDIR=` para empacotadores.

### `index.theme` (forma)
```ini
[Icon Theme]
Name=saudad
Comment=Pixel art icon theme with early-2000s nostalgia
Inherits=Papirus,breeze,Adwaita,hicolor
Example=folder
Directories=16x16/apps,…,symbolic/16x16/status,…
ScaledDirectories=16x16@2/apps,…

[16x16/apps]
Size=16
Context=Applications
Type=Fixed
```

`Inherits` cobre o que falta. O Papirus vem primeiro porque é o mais completo e cobre os ícones de apps. Temas ausentes são pulados. *Chamada minha;* na Fase 0, verificar se o Qt e o GTK pulam mesmo os temas ausentes.

## 8. Repositório (público)

```
saudad/
├─ src/{16,24,32,48}/{apps,places,devices,status,actions,mimetypes,categories,emblems}/
├─ src/symbolic/{16,24}/{status,actions,devices,places,apps}/
├─ aliases.toml
├─ palette/            saudad.gpl  saudad.hex
├─ art/                (opcional) .aseprite
├─ templates/          grades-modelo 16/24/32/48 com margens marcadas
├─ tools/              build.py  lint.py  contact_sheet.py
├─ index.theme.in   install.sh   Makefile
├─ packaging/          rpm/saudad-icon-theme.spec  aur/PKGBUILD  nix/ (flake)
├─ .github/workflows/  ci.yml  release.yml
├─ .github/ISSUE_TEMPLATE/  pedir-icone.yml
├─ docs/               GUIA-DE-ESTILO.md  CONTRIBUINDO.md  pesquisa.md  superpowers/specs/
├─ LICENSE             CC BY-SA 4.0 (arte)
├─ LICENSE-code        MIT (tools/, scripts, empacotamento)
└─ README.md           (dist/ fica no .gitignore)
```

## 9. Pacote pessoal (não publicado)

- Tema `saudad-pessoal` com `Inherits=saudad`, mesma estrutura de `src/` e as mesmas ferramentas (usa o `tools/` do público).
- Contém logos de jogos (`steam_icon_<appid>`, mais as classes `steam_app_<appid>`) e logos de marca (Firefox, Zen, Spotify, Claude, Discord, Obsidian etc.).
- Fica nos dotfiles do Luciano (chezmoi), num diretório próprio. *Chamada minha;* o caminho exato dentro do repositório de dotfiles é definido quando os dotfiles forem tocados, com aprovação.
- Ele é o tema que o sistema do Luciano usa: o `saudad-pessoal` herda o `saudad`, que herda o Papirus.
- No público, apps de marca recebem ícones **genéricos por categoria**, desenhados pelo Luciano (globo para navegadores, nota musical para players). Os aliases apontam para eles, então outra pessoa ainda vê um ícone saudad para o Firefox.

## 10. Integração com o sistema do Luciano (depois, com aprovação)

Ordem e pontos de troca:
1. Instalar `saudad` e `saudad-pessoal` em `~/.local/share/icons`.
2. **grootshell:** `shell.qml` passa a `//@ pragma IconTheme saudad-pessoal`. Isso cobre launcher, switcher, workspaces, bandeja e notificações.
3. **grootshell:** `Icon.qml` deixa de ser `Text` com Material Symbols e passa a ser imagem do tema pelo nome freedesktop, com `smooth: false` e tamanho travado em 16/24/32/48.
   - Uma tabela glifo→nome (no artefato de pesquisa) guia a troca.
   - Uma opção nos Ajustes alterna entre Material e saudad, para dar volta.
   - *O desenho exato desse componente fica para o plano de implementação do grootshell, e só acontece depois da sessão Tahoe.*
4. **grootshell:** mapa por `Id` da bandeja para itens que mandam pixmap (Claude → `claude`).
5. **Dotfiles:**
   - qt5ct/qt6ct `icon_theme=saudad-pessoal`;
   - gsettings e settings.ini do GTK 3/4;
   - `.desktop` de sobreposição para os 16 apps com caminho absoluto: Slack, DaVinci (3), Notion, Figma, App Center, Tor, Burp, Obsidian (2), Stoat, Davincibox, jogos Heroic e Fran Bow.
6. **Flatpak:** `flatpak override --user --filesystem=~/.local/share/icons:ro`, só se algum app não enxergar o tema.

## 11. Escopo por fase

| Fase | Entrega | Critério de pronto |
|---|---|---|
| **0 · Fundação** | Repositório, paleta congelada, grades-modelo, lint, build, contact sheet, CI, `index.theme`. 5 ícones de prova (pasta, terminal, navegador genérico, bateria, rede) em 16/24/32/48 | `make lint build` verde. Tema instalado localmente em `~/.local/share/icons` só para teste, aparece nítido no GTK (Nautilus), no Qt (Dolphin) e num teste com Quickshell, sem tocar no grootshell real |
| **1 · MVP shell** | Cerca de 60 ícones de status e ações (rede, bluetooth, áudio, bateria, notificações, mídia, clima, navegação, energia), coloridos e simbólicos | Cobre todos os glifos que o grootshell usa nas pills, no Control Center, nos painéis e nos Ajustes (tabela glifo→nome). Folha de contato aprovada pelo Luciano |
| **2 · MVP colorido** | Cerca de 35 ícones: pastas (home, desktop, documentos, downloads, imagens, música, vídeos, lixeira vazia/cheia), genéricos de apps (navegador, terminal, editor, arquivos, player, chat, jogos, configurações), tipos de arquivo básicos e dispositivos da bandeja. **Pacote pessoal:** os ~20 apps de uso diário e os jogos | Com as fases 0 e 1, cerca de 100 ícones públicos. Integração da seção 10 feita com aprovação |
| **3 · Cobertura ampla** | Apps GNOME/KDE/COSMIC por aliases e genéricos, Wine (Notepad, Regedit, WordPad), mimetypes, dispositivos | Lista de cobertura gerada pelo build |
| **4 · Publicação** | README com previews, CONTRIBUINDO, primeira release, COPR, AUR, flake Nix, KDE Store | Cada push e publicação autorizado explicitamente |

## 12. Distribuição e versões

- **Versões:** CalVer `AAAA.MM.N` (ex.: `2026.12.0`). Cada release lista ícones novos, redesenhados e renomeados. Renomear um ícone exige deixar um alias com o nome antigo.
- **Release:** uma tag dispara `release.yml`, que roda lint, build e gera `saudad-<versão>.tar.xz` com a folha de contato.
- **Canais, em ordem:**
  1. GitHub Releases;
  2. COPR (`saudad-icon-theme`, noarch);
  3. AUR (`saudad-icon-theme` e `-git`);
  4. flake Nix no repositório;
  5. KDE Store / Pling;
  6. deb via OBS, se houver demanda.
- **Licença:** arte em CC BY-SA 4.0, código em MIT. Toda arte é original; contribuições aceitam a mesma licença (declarado no CONTRIBUINDO).
- **Contribuição:**
  - template de issue "pedir ícone" (nome do app, `Icon=`, `StartupWMClass`, id Flatpak);
  - checklist de PR (escada completa, lint verde, folha de contato, nada de logo de marca).

## 13. Riscos

- **Volume:** cerca de 100 ícones × 4 tamanhos. Mitigação: o 24 pode partir do 32 retocado, e os simbólicos só existem em 16/24.
- **Tamanho de 22 e Threshold:** comportamento a medir na Fase 0.
- **Escala fracionária** de outros usuários: documentada como não suportada.
- **Estilos misturados** onde o tema não cobre: aceito; os aliases e genéricos reduzem o problema.
- **Recolor GTK dos simbólicos** em SVG-de-retângulos: verificar na Fase 0.
- **Concorrência com a sessão Tahoe** no grootshell: a integração só acontece depois.

## 14. O que fica a critério de quem constrói

- A estrutura interna dos scripts Python, testes dos scripts e o formato exato da folha de contato.
- A lista exata de diretórios de contexto, desde que siga a Icon Naming Spec.
- O desenho das grades-modelo.
- A ordem dos ícones dentro de cada fase.

## 14b. Esclarecimentos da revisão (chamadas minhas, marcadas para o Luciano conferir)

- **Herdar do Papirus e do breeze não cria conflito de licença.** `Inherits` é só uma busca em tempo de execução, e nenhum arquivo deles é copiado ou distribuído no saudad. Se o Papirus não estiver instalado, a busca pula para o próximo tema.
- **Paleta:** o Luciano aprova o congelamento depois de ver os 5 ícones de prova desenhados com ela, em tamanho real, sobre o vidro escuro e o claro. Os 5 ícones de prova entram na paleta congelada.
- **Testes da Fase 0:**
  - O tema é instalado em `~/.local/share/icons/saudad` **sem ser ativado**: nenhuma configuração GTK/Qt é alterada, e os apps são abertos com o tema escolhido só para o teste (`GTK_THEME`/`QT` via variável de ambiente ou gsettings temporário, revertido em seguida).
  - O teste do Quickshell usa uma config descartável numa pasta de rascunho, com seu próprio `//@ pragma IconTheme saudad`, rodando lado a lado. O grootshell não é tocado.
  - Desinstalar é apagar a pasta.
- **Repositório:** `~/Documentos/Code/saudad/` ainda não existe. A aprovação deste documento autoriza o `git init` local, sem remote. Criar o repositório no GitHub e fazer push exige autorização à parte.

## 15. Pendências do Luciano (não bloqueiam a Fase 0)

- **Editor (decidido): Aseprite**, para o Luciano revisar e corrigir. Ele autorizou instalar. O Aseprite é pago no site, na Steam e no itch.io; compilar do código-fonte para uso pessoal é permitido pela licença dele.
  - Na Fase 0, quem constrói prepara a paleta `saudad.gpl` e as grades-modelo também como `.aseprite`.
  - A instalação só acontece depois da aprovação deste documento. A compra, se ele preferir comprar em vez de compilar, é feita por ele.
  - O formato-fonte continua PNG indexado.
- Usuário do GitHub em que o repositório vai morar, e quando criá-lo.
