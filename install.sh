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
if ! command -v xfconf-query >/dev/null 2>&1 || ! command -v xfce4-popup-applicationsmenu >/dev/null 2>&1; then
  echo "No se detectó el entorno XFCE completo. Este prototipo requiere Ubuntu 24.04 con XFCE."
  exit 1
fi

for required in \
  "$ASSET_DIR/nexus-wallpaper.svg" \
  "$CONFIG_DIR/gtk-3.0/gtk.css" \
  "$DESKTOP_DIR/welcome.html" \
  "$DESKTOP_DIR/nexus-menu.desktop" \
  "$DESKTOP_DIR/nexus-files.py" \
  "$DESKTOP_DIR/nexus-dock.py" \
  "$DESKTOP_DIR/nexus-login-preview.html" \
  "$DESKTOP_DIR/nexus-control-center.py" \
  "$DESKTOP_DIR/nexus-system-monitor.py" \
  "$DESKTOP_DIR/nexus-diagnostics.py" \
  "$DESKTOP_DIR/nexus-app-center.py" \
  "$DESKTOP_DIR/nexus-personalization.py" \
  "$DESKTOP_DIR/nexus-security-center.py" \
  "$DESKTOP_DIR/nexus-notifications.py" \
  "$DESKTOP_DIR/nexus-notes.py" \
  "$DESKTOP_DIR/nexus-backup.py" \
  "$DESKTOP_DIR/nexus-power.py" \
  "$DESKTOP_DIR/nexus-network.py" \
  "$DESKTOP_DIR/nexus-hub.py" \
  "$DESKTOP_DIR/nexus-calculator.py" \
  "$DESKTOP_DIR/nexus-calendar.py" \
  "$DESKTOP_DIR/nexus-processes.py"; do
  if [[ ! -s "$required" ]]; then
    echo "Falta un archivo necesario: $required"
    exit 1
  fi
done

echo "=========================================="
echo "          NEXUS OS - CONFIGURADOR"
echo "=========================================="
echo "Aplicará el fondo, el tema GTK, la bienvenida y las herramientas NEXUS."
echo "No formatea discos, no cambia particiones ni instala servicios."
echo
read -r -p "¿Continuar? [s/N] " answer
[[ "$answer" =~ ^[sS]$ ]] || { echo "Cancelado."; exit 0; }

APP_DIR="$HOME/.local/share/nexus-os"
USER_APPS="$HOME/.local/share/applications"
mkdir -p "$HOME/.local/share/backgrounds/nexus" "$USER_APPS" "$HOME/.config/gtk-3.0" "$APP_DIR"

echo "[1/4] Copiando identidad visual..."
install -m 0644 "$ASSET_DIR/nexus-wallpaper.svg" "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg"
install -m 0644 "$CONFIG_DIR/gtk-3.0/gtk.css" "$HOME/.config/gtk-3.0/gtk.css"

echo "[2/4] Instalando aplicaciones NEXUS..."
install -m 0644 "$DESKTOP_DIR/welcome.html" "$APP_DIR/welcome.html"
install -m 0644 "$DESKTOP_DIR/nexus-files.py" "$APP_DIR/nexus-files.py"
install -m 0644 "$DESKTOP_DIR/nexus-dock.py" "$APP_DIR/nexus-dock.py"
install -m 0644 "$DESKTOP_DIR/nexus-login-preview.html" "$APP_DIR/nexus-login-preview.html"
install -m 0644 "$DESKTOP_DIR/nexus-control-center.py" "$APP_DIR/nexus-control-center.py"
install -m 0644 "$DESKTOP_DIR/nexus-system-monitor.py" "$APP_DIR/nexus-system-monitor.py"
install -m 0644 "$DESKTOP_DIR/nexus-diagnostics.py" "$APP_DIR/nexus-diagnostics.py"
install -m 0644 "$DESKTOP_DIR/nexus-app-center.py" "$APP_DIR/nexus-app-center.py"
install -m 0644 "$DESKTOP_DIR/nexus-personalization.py" "$APP_DIR/nexus-personalization.py"
install -m 0644 "$DESKTOP_DIR/nexus-security-center.py" "$APP_DIR/nexus-security-center.py"
install -m 0644 "$DESKTOP_DIR/nexus-notifications.py" "$APP_DIR/nexus-notifications.py"
install -m 0644 "$DESKTOP_DIR/nexus-notes.py" "$APP_DIR/nexus-notes.py"
install -m 0644 "$DESKTOP_DIR/nexus-backup.py" "$APP_DIR/nexus-backup.py"
install -m 0644 "$DESKTOP_DIR/nexus-power.py" "$APP_DIR/nexus-power.py"
install -m 0644 "$DESKTOP_DIR/nexus-network.py" "$APP_DIR/nexus-network.py"
install -m 0644 "$DESKTOP_DIR/nexus-hub.py" "$APP_DIR/nexus-hub.py"
install -m 0644 "$DESKTOP_DIR/nexus-calculator.py" "$APP_DIR/nexus-calculator.py"
install -m 0644 "$DESKTOP_DIR/nexus-calendar.py" "$APP_DIR/nexus-calendar.py"
install -m 0644 "$DESKTOP_DIR/nexus-processes.py" "$APP_DIR/nexus-processes.py"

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

cat > "$USER_APPS/nexus-menu.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Menú de aplicaciones
Comment=Abrir el menú de aplicaciones de XFCE
Exec=xfce4-popup-applicationsmenu
Icon=org.xfce.panel.applicationsmenu
Terminal=false
Categories=System;Utility;
DESKTOP

cat > "$USER_APPS/nexus-login-preview.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Vista previa de inicio de sesión
Comment=Ver el concepto visual de inicio de sesión NEXUS
Exec=xdg-open "$APP_DIR/nexus-login-preview.html"
Icon=system-lock-screen
Terminal=false
Categories=Utility;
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

if python3 -c 'import tkinter' >/dev/null 2>&1; then
  cat > "$USER_APPS/nexus-calculator.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Calculator
Comment=Calculadora aritmética ligera
Exec=python3 "$APP_DIR/nexus-calculator.py"
Icon=accessories-calculator
Terminal=false
Categories=Utility;
DESKTOP
  cat > "$USER_APPS/nexus-calendar.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Calendar
Comment=Calendario local
Exec=python3 "$APP_DIR/nexus-calendar.py"
Icon=calendar
Terminal=false
Categories=Office;Calendar;
DESKTOP
  cat > "$USER_APPS/nexus-processes.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Processes
Comment=Consultar procesos en modo solo lectura
Exec=python3 "$APP_DIR/nexus-processes.py"
Icon=utilities-system-monitor
Terminal=false
Categories=System;Monitor;
DESKTOP
  cat > "$USER_APPS/nexus-hub.desktop" "$USER_APPS/nexus-calculator.desktop" "$USER_APPS/nexus-calendar.desktop" "$USER_APPS/nexus-processes.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Hub
Comment=Centro de aplicaciones y herramientas NEXUS
Exec=python3 "$APP_DIR/nexus-hub.py"
Icon=applications-all
Terminal=false
Categories=Utility;
DESKTOP
  cat > "$USER_APPS/nexus-files.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Files
Comment=Explorador ligero de archivos NEXUS
Exec=python3 "$APP_DIR/nexus-files.py"
Icon=system-file-manager
Terminal=false
Categories=Utility;FileManager;
DESKTOP

  cat > "$USER_APPS/nexus-dock.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Dock
Comment=Barra NEXUS con accesos y selector de ventanas
Exec=python3 "$APP_DIR/nexus-dock.py"
Icon=preferences-desktop
Terminal=false
Categories=Utility;
DESKTOP

  cat > "$USER_APPS/nexus-control-center.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Control Center
Comment=Panel de herramientas y configuración NEXUS
Exec=python3 "$APP_DIR/nexus-control-center.py"
Icon=preferences-system
Terminal=false
Categories=Settings;Utility;
DESKTOP
  cat > "$USER_APPS/nexus-system-monitor.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS System Monitor
Comment=Consultar CPU, memoria y almacenamiento
Exec=python3 "$APP_DIR/nexus-system-monitor.py"
Icon=utilities-system-monitor
Terminal=false
Categories=System;Monitor;
DESKTOP
  cat > "$USER_APPS/nexus-diagnostics.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Diagnostics
Comment=Comprobar componentes y recursos del sistema
Exec=python3 "$APP_DIR/nexus-diagnostics.py"
Icon=utilities-system-monitor
Terminal=false
Categories=System;Utility;
DESKTOP
  cat > "$USER_APPS/nexus-personalization.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Personalization
Comment=Elegir temas y fondos para NEXUS
Exec=python3 "$APP_DIR/nexus-personalization.py"
Icon=preferences-desktop-theme
Terminal=false
Categories=Settings;DesktopSettings;
DESKTOP
  cat > "$USER_APPS/nexus-notifications.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Notifications Center
Comment=Bandeja local de notificaciones y avisos
Exec=python3 "$APP_DIR/nexus-notifications.py"
Icon=preferences-system-notifications
Terminal=false
Categories=Utility;
DESKTOP
  cat > "$USER_APPS/nexus-security-center.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Security Center
Comment=Resumen local de seguridad en modo solo lectura
Exec=python3 "$APP_DIR/nexus-security-center.py"
Icon=security-high
Terminal=false
Categories=System;Security;
DESKTOP
  cat > "$USER_APPS/nexus-notes.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Notes
Comment=Notas locales ligeras
Exec=python3 "$APP_DIR/nexus-notes.py"
Icon=accessories-text-editor
Terminal=false
Categories=Utility;
DESKTOP
  cat > "$USER_APPS/nexus-backup.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Backup
Comment=Crear y verificar copias ZIP
Exec=python3 "$APP_DIR/nexus-backup.py"
Icon=drive-harddisk
Terminal=false
Categories=Utility;Archiving;
DESKTOP
  cat > "$USER_APPS/nexus-power.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Power
Comment=Consultar información de batería y energía
Exec=python3 "$APP_DIR/nexus-power.py"
Icon=battery
Terminal=false
Categories=System;Monitor;
DESKTOP
  cat > "$USER_APPS/nexus-network.desktop" "$USER_APPS/nexus-hub.desktop" "$USER_APPS/nexus-calculator.desktop" "$USER_APPS/nexus-calendar.desktop" "$USER_APPS/nexus-processes.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS Network
Comment=Diagnóstico local de red
Exec=python3 "$APP_DIR/nexus-network.py"
Icon=network-workgroup
Terminal=false
Categories=System;Network;
DESKTOP
  cat > "$USER_APPS/nexus-app-center.desktop" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS App Center
Comment=Explorar e instalar programas con autorización
Exec=python3 "$APP_DIR/nexus-app-center.py"
Icon=system-software-install
Terminal=false
Categories=System;PackageManager;
DESKTOP
  echo "NEXUS Files, Dock, Control Center, System Monitor, Diagnostics, App Center y Personalization disponibles (Tkinter detectado)."
else
  cat > "$USER_APPS/nexus-files.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS - Archivos (Thunar)
Comment=Abrir el explorador de archivos XFCE
Exec=thunar
Icon=system-file-manager
Terminal=false
Categories=Utility;FileManager;
DESKTOP
  rm -f "$USER_APPS/nexus-dock.desktop" "$USER_APPS/nexus-control-center.desktop" "$USER_APPS/nexus-system-monitor.desktop" "$USER_APPS/nexus-diagnostics.desktop" "$USER_APPS/nexus-app-center.desktop" "$USER_APPS/nexus-security-center.desktop" "$USER_APPS/nexus-notifications.desktop" "$USER_APPS/nexus-notes.desktop" "$USER_APPS/nexus-backup.desktop" "$USER_APPS/nexus-power.desktop" "$USER_APPS/nexus-network.desktop"
  echo "Tkinter no está instalado: se usará Thunar y no se crearán las aplicaciones Tkinter."
fi

echo "[3/4] Aplicando fondo de escritorio..."
xfconf-query -c xfce4-desktop -p /backdrop/screen0/monitor0/image-path \
  -n -t string -s "$HOME/.local/share/backgrounds/nexus/nexus-wallpaper.svg" \
  2>/dev/null || true

echo "[4/4] Finalizando..."
echo
echo "NEXUS OS Prototype 2.1 quedó aplicado al usuario actual."
echo "Buscá las aplicaciones NEXUS en el menú de XFCE."
echo "El selector de ventanas del Dock requiere wmctrl; el resto funciona sin él."
echo "System Monitor actualiza CPU, RAM y disco mientras la ventana permanece abierta."
echo "Diagnostics realiza comprobaciones locales de solo lectura."
echo "App Center instala paquetes solo tras confirmación y autorización del sistema."
echo "Personalization aplica temas y fondos en el usuario actual."
echo "Security Center realiza comprobaciones locales de solo lectura."
echo "Notifications Center guarda avisos localmente; no intercepta avisos del sistema."
echo "Notes guarda notas locales en el perfil del usuario."
echo "Backup crea y verifica archivos ZIP sin borrar originales."
echo "Power y Network muestran información local en modo lectura."
echo "NEXUS Hub centraliza el acceso a las herramientas instaladas."
echo "Calculator y Calendar funcionan localmente; Processes consulta /proc en modo lectura."
echo "El panel original de XFCE no se modifica."
echo "Si algún cambio visual no aparece, cerrá sesión y volvé a entrar."
