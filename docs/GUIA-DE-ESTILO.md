# Guia de estilo do saudad

Direção: **Luna Pixel**. Pixel art com a nostalgia do Windows XP, desenhada do zero. Nenhum pixel é decalcado da Microsoft nem de outros temas.

## Tamanhos

- Coloridos, desenhados à mão: **16, 24, 32, 48**. Cada tamanho é redesenhado, não reduzido.
- Gerados pelo build (vizinho mais próximo): 64 (32×2), 96 (48×2), 128 (32×4), 256 (32×8), e os diretórios `@2`.
- Simbólicos (1 bit): **16 e 24**.
- O 24 também atende pedidos de 22 (`Threshold=2`).

## Área útil

| Tamanho | Silhueta máxima | Margem |
|---|---|---|
| 16 | 14×14 | 1 px |
| 24 | 20×20 | 2 px |
| 32 | 28×28 | 2 px |
| 48 | 42×42 | 3 px |

As grades-modelo em `templates/` marcam essa área em vermelho.

## Luz, sombreamento e contorno

- Luz de cima à esquerda.
- Cada cor tem uma rampa de 3 tons (claro, médio, escuro), mais o branco de brilho (`w`).
- **Contorno de 1px** com o tom `*-contorno` da própria cor, nunca preto puro. Detalhes internos não levam contorno, só troca de tom.
- Sem anti-aliasing. Curvas em degraus regulares, sem pixels soltos.
- Sombra (`s`, a única cor semitransparente) só a partir de 32: 1px, para baixo e à direita.

## Simbólicos

- Só `#` e `.`.
- O build gera SVG de retângulos `#bebebe`, que o GTK recolore. O nome ganha o sufixo `-symbolic` no build, nunca na fonte.

## Paleta

No máximo 32 cores, com a fonte da verdade em `palette/saudad.toml`. Rascunho atual, até ser congelada:

| Caractere | Cor | Nome |
|---|---|---|
| `y` | `#FFE38A` | amarelo-claro |
| `Y` | `#F7C843` | amarelo-medio |
| `u` | `#D9971A` | amarelo-escuro |
| `U` | `#7A4E06` | amarelo-contorno |
| `b` | `#7DB2FF` | azul-claro |
| `B` | `#2F6FE4` | azul-medio |
| `n` | `#1A47B8` | azul-escuro |
| `N` | `#0A2366` | azul-contorno |
| `g` | `#9BE07F` | verde-claro |
| `G` | `#46B43D` | verde-medio |
| `v` | `#257F28` | verde-escuro |
| `V` | `#0E4415` | verde-contorno |
| `c` | `#F5F4EF` | cinza-claro |
| `C` | `#D6D3C8` | cinza-medio |
| `x` | `#A19D90` | cinza-escuro |
| `X` | `#45433C` | cinza-contorno |
| `r` | `#FF9A7A` | vermelho-claro |
| `R` | `#E3502E` | vermelho-medio |
| `e` | `#A8301A` | vermelho-escuro |
| `E` | `#58150A` | vermelho-contorno |
| `d` | `#FFE98C` | dourado-claro |
| `D` | `#F6C531` | dourado-medio |
| `f` | `#CC8D0E` | dourado-escuro |
| `F` | `#6B4300` | dourado-contorno |
| `w` | `#FFFFFF` | brilho |
| `k` | `#0E1420` | tinta |
| `s` | `#10142055` | sombra |
| `#` | `#BEBEBE` | simbolico |
