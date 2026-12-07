#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="${NEXUS_VERSION:-2.2.0}"
ARCH="${NEXUS_ARCH:-all}"
PKG="$ROOT/build/nexus-os"
OUT="$ROOT/dist"
rm -rf "$PKG" "$OUT"
mkdir -p "$PKG/DEBIAN" "$PKG/opt/nexus-os" "$PKG/usr/share/applications" "$OUT"
cat > "$PKG/DEBIAN/control" <<CONTROL
Package: nexus-os
Version: $VERSION
Section: x11
Priority: optional
Architecture: $ARCH
Maintainer: NEXUS OS Community
Depends: python3, python3-tk, xfce4, xfconf, xdg-utils, thunar
Description: NEXUS OS desktop layer for Ubuntu 24.04 XFCE
 A lightweight Spanish-language desktop customization and toolkit
 built on top of Ubuntu 24.04 LTS and XFCE.
CONTROL
cp -a "$ROOT/install.sh" "$ROOT/README.md" "$ROOT/assets" "$ROOT/config" "$ROOT/desktop" "$PKG/opt/nexus-os/"
chmod 0755 "$PKG/opt/nexus-os/install.sh"
cat > "$PKG/usr/share/applications/nexus-setup.desktop" <<'DESKTOP'
[Desktop Entry]
Version=1.0
Type=Application
Name=NEXUS OS - Configurar escritorio
Comment=Aplicar el escritorio y las herramientas NEXUS al usuario actual
Exec=xfce4-terminal --command=/opt/nexus-os/install.sh
Icon=preferences-desktop-theme
Terminal=false
Categories=Settings;System;
DESKTOP
dpkg-deb --root-owner-group --build "$PKG" "$OUT/nexus-os_${VERSION}_all.deb"
(cd "$OUT" && sha256sum "nexus-os_${VERSION}_all.deb" > SHA256SUMS)
printf 'Package built: %s\n' "$OUT/nexus-os_${VERSION}_all.deb"
