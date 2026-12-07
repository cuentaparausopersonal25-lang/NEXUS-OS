# Paquete instalable NEXUS OS

Este paquete instala la capa de escritorio NEXUS sobre **Ubuntu 24.04 LTS con XFCE**. No es una distribución independiente ni una ISO booteable.

## Instalar

Descargá el archivo `.deb` del artefacto **NEXUS OS Ubuntu 24.04 package** de GitHub Actions y, en Ubuntu 24.04 XFCE, ejecutá:

```bash
sudo apt install ./nexus-os_2.2.0_all.deb
```

Después abrí **NEXUS OS - Configurar escritorio** desde el menú. El asistente aplica la personalización y las herramientas al usuario que inició sesión. También podés ejecutarlo desde una terminal:

```bash
/opt/nexus-os/install.sh
```

El instalador de usuario solicita confirmación y no debe ejecutarse como root. No particiona discos ni reemplaza el sistema operativo.

## Requisitos

- Ubuntu 24.04 LTS de 64 bits.
- Sesión XFCE.
- Conexión a Internet durante la instalación del paquete para resolver dependencias APT.
- Python 3 y Tkinter (se declaran como dependencias).

## Verificar descarga

Compará el SHA-256 del paquete con el archivo `SHA256SUMS` incluido en el mismo artefacto.

## Alcance

Este `.deb` es una vía instalable de la capa NEXUS sobre Ubuntu XFCE. La ISO propia, el arranque live y la instalación desde USB siguen siendo etapas separadas y no se consideran listas hasta superar pruebas automatizadas de arranque e instalación en una máquina virtual.
