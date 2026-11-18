#!/usr/bin/env bash
# install.sh [--user|--system] [--dist DIR] [--uninstall]
# Copia o tema para o diretório de ícones. Não altera nenhuma configuração de tema.
set -euo pipefail
mode=user dist="$(cd "$(dirname "$0")" && pwd)/dist" uninstall=0
while [ $# -gt 0 ]; do
  case "$1" in
    --user) mode=user ;;
    --system) mode=system ;;
    --dist) dist="$2"; shift ;;
    --uninstall) uninstall=1 ;;
    *) echo "opção desconhecida: $1" >&2; exit 2 ;;
  esac; shift
done
if [ "$mode" = system ]; then base=/usr/share/icons; else base="$HOME/.local/share/icons"; fi
target="$base/saudad"
if [ "$uninstall" = 1 ]; then rm -rf "$target"; echo "removido: $target"; exit 0; fi
[ -f "$dist/saudad/index.theme" ] || { echo "rode 'make build' antes (não achei $dist/saudad)" >&2; exit 1; }
mkdir -p "$base"
rm -rf "$target"
cp -a "$dist/saudad" "$target"
if command -v gtk-update-icon-cache >/dev/null; then gtk-update-icon-cache -f -t -q "$target" || true; fi
echo "instalado: $target (o tema não foi ativado)"
