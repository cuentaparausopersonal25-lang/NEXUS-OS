#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="$SCRIPT_DIR/config"
ASSET_DIR="$SCRIPT_DIR/assets"
DESKTOP_DIR="$SCRIPT_DIR/desktop"

if [[ "${EUID}" -eq 0 ]]; then
  echo "No ejecutes este instalador como root. Usá tu usuario normal."
  exit 1
fi
if ! command -v xfconf-query >/dev/null 2>&1; then
  echo "No se detectó XFCE. Este prototipo está diseñado para Ubuntu 24.04 con XFCE."
  exit 1
fi
for required in "$ASSET_DIR/nexus-wallpaper.svg" "$CONFIG_DIR/gtk-3.0/gtk.css" "$DESKTOP_DIR/welcome.html"; do
  if [[ ! -s "$required" ]]; then
    echo "Falta un archivo necesario: $required"
    exit 1
  fi
done

echo "=========================================="
echo "          NEXUS OS - CONFIGURADOR"
echo "=========================================="
echo "Aplicará el fondo, el tema GTK y el centro de bienvenida."
echo "No formatea discos, no cambia particiones ni instala IA."
echo "No instala paquetes ni agrega servicios en segundo plano."
echo
read -r -p "¿Continuar? [s/N] " answer
[[ "$answer" =~ ^[sS]$ ]] || { echo "Cancelado."; exit 0; }

APP_DIR="$HOME/.local/share/nexus-os"
USER_APPS="$HOME/.local/share/applications"
mkdir -p "$HOME/.local/share/backgrounds/nexus" "$USER_APPS" "$HOME/.config/gtk-3.0" "$APP_DIR"

echo "[1/4] Copiando identidad visual..."
install -m 0644 "$ASSET_DIR/nexus-wallpaper.svg" "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg"
install -m 0644 "$CONFIG_DIR/gtk-3.0/gtk.css" "$HOME/.config/gtk-3.0/gtk.css"

echo "[2/4] Instalando centro de bienvenida..."
install -m 0644 "$DESKTOP_DIR/welcome.html" "$APP_DIR/welcome.html"
cat > "$USER_APPS/nexus-welcome.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS OS - Bienvenida
Comment=Centro de bienvenida de NEXUS OS
Exec=xdg-open "$APP_DIR/welcome.html"
Icon=computer
Terminal=false
Categories=Utility;
DESKTOP

echo "[3/4] Creando accesos rápidos..."
cat > "$USER_APPS/nexus-files.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Archivos
Comment=Abrir el explorador de archivos
Exec=thunar
Icon=system-file-manager
Terminal=false
Categories=Utility;FileManager;
DESKTOP
cat > "$USER_APPS/nexus-settings.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Configuración
Comment=Configurar el escritorio XFCE
Exec=xfce4-settings-manager
Icon=preferences-system
Terminal=false
Categories=Settings;
DESKTOP
cat > "$USER_APPS/nexus-terminal.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Terminal
Comment=Abrir una terminal
Exec=xfce4-terminal
Icon=utilities-terminal
Terminal=false
Categories=System;TerminalEmulator;
DESKTOP

echo "[4/4] Aplicando fondo de escritorio..."
xfconf-query -c xfce4-desktop -p /backdrop/screen0/monitor0/image-path \
  -n -t string -s "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg" \
  2>/dev/null || true

echo
echo "NEXUS OS Prototype 0.3 quedó aplicado al usuario actual."
echo "Buscá NEXUS en el menú de aplicaciones para abrir sus accesos."
echo "Si algún cambio visual no aparece, cerrá sesión y volvé a entrar."
