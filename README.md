# NEXUS OS — versión 2.2

**NEXUS OS** es una capa de escritorio Linux ligera basada en Ubuntu 24.04 LTS y XFCE. Incluye herramientas propias en Python/Tkinter, tema oscuro azul/violeta y configuración para el usuario actual.

## Novedad 2.2: paquete Ubuntu instalable
- Se agrega un paquete Debian `.deb` generado automáticamente en GitHub Actions.
- Instala los archivos de NEXUS en `/opt/nexus-os` y agrega un acceso al configurador desde el menú XFCE.
- Incluye dependencias declaradas para Ubuntu 24.04 XFCE.
- Genera `SHA256SUMS` para verificar la descarga.
- El paquete instala la capa NEXUS sobre Ubuntu; **todavía no es una ISO independiente ni reemplaza Ubuntu**.

## Herramientas incluidas
- **NEXUS Hub**: lanzador con búsqueda y filtros por categoría.
- **NEXUS Files**: explorador de archivos local.
- **NEXUS Dock**: barra de accesos rápidos.
- **NEXUS Control Center**: accesos a la configuración de XFCE.
- **NEXUS System Monitor** y **NEXUS Processes**: información del sistema y procesos en modo lectura.
- **NEXUS Diagnostics**: comprobaciones locales.
- **NEXUS App Center**: catálogo APT; instalar requiere confirmación y autorización.
- **NEXUS Personalization**: paletas y fondos.
- **NEXUS Security Center**: comprobaciones de seguridad en modo lectura.
- **NEXUS Notifications Center**, **Notes** y **Backup**.
- **NEXUS Power** y **Network**.
- **NEXUS Calculator** y **Calendar**.
- Centro de bienvenida y vista previa conceptual de inicio de sesión.

## Descargar e instalar el paquete

1. Abrí [GitHub Actions](https://github.com/cuentaparausopersonal25-lang/NEXUS-OS/actions/workflows/build-package.yml).
2. Entrá al último workflow **Build NEXUS OS Ubuntu package** que haya terminado correctamente.
3. En **Artifacts**, descargá `NEXUS-OS-Ubuntu-24.04-package` y extraé el ZIP.
4. En una instalación de **Ubuntu 24.04 de 64 bits con XFCE**, abrí una terminal en la carpeta extraída y ejecutá:

```bash
sudo apt install ./nexus-os_2.2.0_all.deb
```

5. Abrí **NEXUS OS - Configurar escritorio** desde el menú de aplicaciones y confirmá la configuración.

También podés descargar el código y ejecutar `./install.sh` como usuario normal. No ejecutes ese configurador con `sudo`.

## Requisitos y seguridad
- Ubuntu 24.04 LTS de 64 bits con sesión XFCE.
- El paquete declara Python 3, Tkinter, XFCE, xfconf, xdg-utils y Thunar como dependencias.
- El configurador de usuario pide confirmación, no particiona discos, no formatea unidades y no reemplaza el sistema operativo.
- Probalo primero en una máquina virtual. No lo instales sobre tu Windows ni sobre tu equipo principal sin respaldo.

## Estado del proyecto
- **Disponible en código:** capa de escritorio NEXUS 2.2 y empaquetado `.deb`.
- **Pendiente:** ISO propia booteable, sesión live, instalador gráfico propio y pruebas de instalación automatizadas en una máquina virtual.
- La campaña de 100 objetivos está en [ROADMAP-100.md](ROADMAP-100.md). No se marcan objetivos hasta implementarlos y validarlos.

## Desarrollo
- `install.sh`: configurador por usuario.
- `packaging/build-deb.sh`: construcción del paquete Debian.
- `packaging/README.md`: instrucciones del paquete.
- `.github/workflows/validate.yml`: validación de código.
- `.github/workflows/build-package.yml`: construcción del paquete instalable.
