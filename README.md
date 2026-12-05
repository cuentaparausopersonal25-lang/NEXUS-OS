# NEXUS OS — prototipo 0.4

**NEXUS OS** es un prototipo de distribución Linux ligera basado en Ubuntu 24.04 LTS y XFCE.

## Novedades de 0.4

- Tema GTK 3 oscuro azul/violeta.
- Fondo de escritorio NEXUS.
- Centro de bienvenida local.
- Acceso NEXUS al menú nativo de aplicaciones de XFCE.
- Accesos directos para Archivos, Configuración y Terminal.
- Instalador sin paquetes adicionales ni servicios residentes.
- Validación automática de archivos en GitHub Actions.

## Estado real

Esta versión personaliza XFCE; **no es todavía una ISO booteable ni un sistema operativo independiente**. El menú de aplicaciones sigue siendo el de XFCE: NEXUS agrega un acceso directo, no reemplaza el componente del sistema. Tampoco reemplaza Windows, instala un kernel propio ni modifica particiones.

## Requisitos para probar

- Ubuntu 24.04 de 64 bits con XFCE completo.
- Comandos `xfconf-query` y `xfce4-popup-applicationsmenu`.
- Usuario normal (no root).
- Copia de seguridad de tus configuraciones.

No lo ejecutes en Windows ni en tu PC principal todavía. Probalo primero en una máquina virtual o equipo de prueba.

## Instalación

1. Descargá el repositorio completo en Ubuntu 24.04 con XFCE.
2. Abrí una terminal dentro de la carpeta.
3. Ejecutá:

```bash
chmod +x install.sh
./install.sh
```

4. Revisá el resumen y confirmá con `s`.

El instalador copia archivos a tu carpeta personal, crea accesos locales y cambia el fondo XFCE. No instala paquetes ni modifica particiones. Luego buscá **NEXUS - Menú de aplicaciones** en el menú de XFCE.

## Archivos principales

- `install.sh`: aplica la personalización.
- `config/gtk-3.0/gtk.css`: tema GTK.
- `config/xfce/README.md`: notas sobre integración del menú.
- `desktop/welcome.html`: centro de bienvenida.
- `desktop/nexus-menu.desktop`: definición del acceso al menú.
- `assets/nexus-wallpaper.svg`: fondo de NEXUS.
- `.github/workflows/validate.yml`: validación automática.

## Próximas etapas

1. Diseñar un panel XFCE con lanzadores NEXUS y lista de ventanas.
2. Crear aplicaciones NEXUS adicionales.
3. Probar compatibilidad en máquinas virtuales.
4. Preparar una ISO reproducible en la nube y verificar su arranque antes de publicarla.
