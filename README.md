# NEXUS OS — proyecto inicial

**NEXUS OS** es el nombre provisional de una distribución Linux ligera, basada en Ubuntu LTS y con escritorio XFCE personalizado.

## Objetivo de esta primera versión

Esta entrega es el **prototipo de personalización**, no una ISO instalable todavía. Incluye:
- Instalador de personalización para una instalación Ubuntu/XFCE existente.
- Menú de bienvenida y configuración inicial.
- Tema visual oscuro azul/violeta y fondo SVG.
- Aplicaciones opcionales: no instala IA local ni servicios pesados.
- Flujo de GitHub Actions para validar los archivos sin usar tu PC.

## Requisitos

- Ubuntu 24.04 LTS de 64 bits con XFCE.
- Usuario con permisos `sudo`.
- 2 GB de RAM pueden servir para el escritorio XFCE, aunque el rendimiento depende del equipo.
- Conexión a Internet durante la instalación de paquetes.

> No ejecutes el instalador en tu Windows ni en tu PC principal todavía. Primero probalo en una máquina virtual o en una instalación de prueba. Hacé copia de seguridad.

## Instalación de prueba

1. Descargá una instalación limpia de Ubuntu 24.04 y elegí XFCE (o instalá `xubuntu-desktop`).
2. Copiá esta carpeta al sistema de prueba.
3. Abrí una terminal dentro de la carpeta.
4. Ejecutá:

```bash
chmod +x install.sh
./install.sh
```

El instalador muestra lo que va a hacer y pide confirmación antes de modificar el escritorio. No elimina archivos personales.

## Qué NO hace todavía

- No es una ISO booteable.
- No reemplaza Windows ni modifica particiones.
- No instala un kernel propio.
- No incluye IA local, minería, telemetría propia ni servicios residentes.
- No promete compatibilidad con todo el hardware.

## Próximas etapas

1. Probar la personalización en una máquina virtual.
2. Crear identidad visual, menú, panel y aplicaciones propias.
3. Preparar una imagen ISO reproducible en un runner de nube.
4. Probar arranque UEFI/BIOS, Wi-Fi, audio, gráficos y suspensión.
5. Publicar versiones firmadas y sumas SHA256.

## Estructura

- `install.sh`: instalador seguro de personalización.
- `config/`: configuración inicial XFCE.
- `assets/`: identidad visual.
- `.github/workflows/`: validación automática en GitHub.
