# NEXUS OS — prototipo 0.2

**NEXUS OS** es el prototipo de una distribución Linux ligera, basada en Ubuntu LTS y con escritorio XFCE personalizado.

## Novedades de 0.2

- Tema GTK 3 oscuro con identidad visual azul y violeta.
- Fondo SVG de NEXUS.
- Acceso de bienvenida local al README del proyecto.
- Instalador que aplica el tema al usuario actual.
- Validación automática de los archivos en GitHub Actions.
- Sin IA local, paquetes adicionales, procesos residentes ni servicios en segundo plano.

## Estado del proyecto

Esta entrega es una **personalización inicial de XFCE**, no una distribución independiente ni una ISO booteable todavía. No reemplaza Windows, no instala un kernel propio y no modifica particiones.

## Requisitos para probar

- Ubuntu 24.04 de 64 bits con XFCE.
- Usuario normal (no root).
- Copia de seguridad de los archivos importantes.

No lo ejecutes en tu Windows ni en tu PC principal todavía. Primero probalo en un entorno de prueba compatible. El instalador modifica el tema GTK del usuario y el fondo del escritorio.

## Instalación de prueba

1. Descargá el repositorio completo en un equipo de prueba con Ubuntu 24.04 y XFCE.
2. Abrí una terminal dentro de la carpeta del proyecto.
3. Ejecutá:

```bash
chmod +x install.sh
./install.sh
```

4. Leé el resumen y confirmá con `s` si querés aplicar los cambios.

Para volver al tema GTK anterior, restaurá tu archivo de configuración anterior o eliminá `~/.config/gtk-3.0/gtk.css` y cerrá sesión. Para el fondo, elegí otra imagen desde la configuración del escritorio XFCE.

## Estructura

- `install.sh`: aplica la personalización al usuario actual.
- `config/gtk-3.0/gtk.css`: tema GTK 3 ligero.
- `assets/nexus-wallpaper.svg`: fondo de NEXUS.
- `.github/workflows/validate.yml`: validación automática.

## Próximas etapas

1. Diseñar el panel y menú XFCE sin reemplazar la configuración del usuario a ciegas.
2. Crear aplicaciones propias y un explorador de archivos personalizado.
3. Probar compatibilidad en máquinas virtuales o equipos de prueba.
4. Preparar una ISO reproducible en un runner de nube y verificar su arranque antes de publicarla.
