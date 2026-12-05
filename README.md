# NEXUS OS — prototipo 0.5

**NEXUS OS** es un prototipo de distribución Linux ligera basado en Ubuntu 24.04 LTS y XFCE.

## Novedades de 0.5

- Tema GTK 3 oscuro azul/violeta y fondo NEXUS.
- Centro de bienvenida local actualizado.
- Acceso NEXUS al menú nativo de aplicaciones de XFCE.
- **NEXUS Files**, explorador liviano opcional hecho con Python + Tkinter.
- NEXUS Files permite navegar carpetas, subir al directorio superior, volver al inicio, filtrar nombres en la carpeta actual, abrir archivos con la aplicación predeterminada y crear carpetas.
- Si Tkinter no está disponible, el instalador configura el acceso de Archivos para abrir Thunar. No instala paquetes automáticamente.
- Sin servicios residentes ni procesos en segundo plano.

## Estado real

Esta versión personaliza XFCE y agrega una pequeña aplicación de archivos. **No es todavía una ISO booteable ni un sistema operativo independiente**. El menú sigue siendo el de XFCE y el explorador alternativo no reemplaza todas las funciones avanzadas de Thunar. No instala un kernel propio, no reemplaza Windows y no modifica particiones.

## Requisitos para probar

- Ubuntu 24.04 de 64 bits con XFCE completo.
- Comandos `xfconf-query` y `xfce4-popup-applicationsmenu`.
- Python 3.
- Tkinter para usar la interfaz NEXUS Files; si falta, se usa Thunar.
- Usuario normal (no root).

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
5. Buscá **NEXUS Files** en Aplicaciones si Tkinter está instalado; de lo contrario, buscá **NEXUS - Archivos (Thunar)**.

El instalador copia archivos a tu carpeta personal, crea accesos locales y cambia el fondo XFCE. No instala paquetes ni modifica particiones.

## Archivos principales

- `install.sh`: aplica la personalización y elige el explorador disponible.
- `desktop/nexus-files.py`: aplicación NEXUS Files basada en la biblioteca estándar Tkinter.
- `desktop/welcome.html`: centro de bienvenida.
- `desktop/nexus-menu.desktop`: definición del acceso al menú.
- `config/gtk-3.0/gtk.css`: tema GTK.
- `config/xfce/README.md`: notas sobre integración XFCE.
- `assets/nexus-wallpaper.svg`: fondo de NEXUS.
- `.github/workflows/validate.yml`: validación automática.

## Próximas etapas

1. Diseñar un panel XFCE con lanzadores NEXUS y lista de ventanas.
2. Ampliar aplicaciones NEXUS manteniendo bajo consumo.
3. Probar compatibilidad visual y funcional en máquinas virtuales.
4. Preparar una ISO reproducible en la nube y verificar su arranque antes de publicarla.
