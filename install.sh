#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="$SCRIPT_DIR/config"
ASSET_DIR="$SCRIPT_DIR/assets"

if [[ "${EUID}" -eq 0 ]]; then
  echo "No ejecutes este instalador como root. Usá tu usuario normal."
  exit 1
fi

if ! command -v xfconf-query >/dev/null 2>&1; then
  echo "No se detectó XFCE. Este prototipo está diseñado para Ubuntu 24.04 con XFCE."
  exit 1
fi

if [[ ! -s "$ASSET_DIR/nexus-wallpaper.svg" || ! -s "$CONFIG_DIR/gtk-3.0/gtk.css" ]]; then
  echo "Faltan archivos del tema. Volvé a descargar el repositorio completo."
  exit 1
fi

echo "=========================================="
echo "          NEXUS OS - CONFIGURADOR"
echo "=========================================="
echo "Este prototipo aplica el fondo y el tema GTK de NEXUS OS."
echo "No formatea discos, no cambia particiones y no instala IA."
echo "No instala paquetes ni mantiene servicios en segundo plano."
echo
read -r -p "¿Continuar? [s/N] " answer
[[ "$answer" =~ ^[sS]$ ]] || { echo "Cancelado."; exit 0; }

echo "[1/4] Preparando carpetas del usuario..."
mkdir -p "$HOME/.local/share/backgrounds/nexus"
mkdir -p "$HOME/.local/share/applications"
mkdir -p "$HOME/.config/gtk-3.0"

echo "[2/4] Copiando fondo..."
install -m 0644 "$ASSET_DIR/nexus-wallpaper.svg" \
  "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg"

echo "[3/4] Aplicando tema GTK ligero..."
install -m 0644 "$CONFIG_DIR/gtk-3.0/gtk.css" \
  "$HOME/.config/gtk-3.0/gtk.css"

xfconf-query -c xfce4-desktop -p /backdrop/screen0/monitor0/image-path \
  -n -t string -s "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg" \
  2>/dev/null || true

cat > "$HOME/.local/share/applications/nexus-welcome.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=Bienvenido a NEXUS OS
Comment=Información del prototipo NEXUS OS
Exec=xdg-open "$SCRIPT_DIR/README.md"
Icon=computer
Terminal=false
Categories=Utility;
DESKTOP

echo "[4/4] Finalizado."
echo
echo "NEXUS OS Prototype 0.2 quedó aplicado al usuario actual."
echo "Cerrá sesión y volvé a entrar si algún cambio no aparece."
