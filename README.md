# NEXUS OS — prototipo 0.3

**NEXUS OS** es un prototipo de distribución Linux ligera basado en Ubuntu 24.04 LTS y XFCE.

## Novedades de 0.3

- Tema GTK 3 oscuro azul/violeta.
- Fondo de escritorio NEXUS.
- Centro de bienvenida local en HTML.
- Accesos de aplicaciones para Archivos, Configuración y Terminal.
- Instalador sin servicios residentes ni instalación de paquetes.
- Validación automática en GitHub Actions.

## Estado real

Esto sigue siendo una personalización de XFCE, **no una ISO booteable ni un sistema operativo independiente**. No reemplaza Windows, no instala un kernel propio y no modifica particiones.

## Requisitos para probar

- Ubuntu 24.04 de 64 bits con XFCE.
- Usuario normal (no root).
- Las aplicaciones estándar de XFCE: Thunar, XFCE Settings y XFCE Terminal.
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

El instalador copia archivos a tu carpeta personal, crea accesos directos locales y cambia el fondo XFCE. No instala paquetes ni modifica particiones.

## Archivos principales

- `install.sh`: aplica la personalización.
- `config/gtk-3.0/gtk.css`: tema GTK.
- `desktop/welcome.html`: centro de bienvenida offline.
- `assets/nexus-wallpaper.svg`: fondo de NEXUS.
- `.github/workflows/validate.yml`: controles automáticos.

## Próximas etapas

1. Diseñar y probar un panel XFCE propio con menú y lista de ventanas.
2. Desarrollar aplicaciones NEXUS adicionales.
3. Probar compatibilidad en máquinas virtuales.
4. Preparar una ISO reproducible en la nube y verificar su arranque antes de publicarla.
