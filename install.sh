#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="$SCRIPT_DIR/config"
ASSET_DIR="$SCRIPT_DIR/assets"

if [[ "${EUID}" -eq 0 ]]; then
  echo "No ejecutes este instalador como root. Usá tu usuario normal; sudo se solicitará cuando haga falta."
  exit 1
fi

if ! command -v xfconf-query >/dev/null 2>&1; then
  echo "No se detectó XFCE. Este prototipo está diseñado para Ubuntu 24.04 con XFCE."
  exit 1
fi

echo "=========================================="
echo "          NEXUS OS - CONFIGURADOR"
echo "=========================================="
echo "Este prototipo personaliza el escritorio XFCE."
echo "No formatea discos, no cambia particiones y no instala IA."
echo
read -r -p "¿Continuar? [s/N] " answer
[[ "$answer" =~ ^[sS]$ ]] || { echo "Cancelado."; exit 0; }

echo "[1/4] Preparando carpeta de usuario..."
mkdir -p "$HOME/.local/share/backgrounds/nexus"
mkdir -p "$HOME/.local/share/applications"

echo "[2/4] Copiando fondo..."
install -m 0644 "$ASSET_DIR/nexus-wallpaper.svg" \
  "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg"

echo "[3/4] Aplicando configuración básica de XFCE..."
# Cambia el fondo solo si el canal de XFCE está disponible.
if command -v xfconf-query >/dev/null 2>&1; then
  xfconf-query -c xfce4-desktop -p /backdrop/screen0/monitor0/image-path \
    -n -t string -s "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg" \
    2>/dev/null || true
fi

cat > "$HOME/.local/share/applications/nexus-welcome.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=Bienvenido a NEXUS OS
Comment=Información del prototipo NEXUS OS
Exec=xdg-open https://github.com/
Icon=computer
Terminal=false
Categories=Utility;
DESKTOP

echo "[4/4] Finalizado."
echo
echo "NEXUS OS Prototype quedó aplicado al usuario actual."
echo "Cerrá sesión y volvé a entrar si algún cambio no aparece."
