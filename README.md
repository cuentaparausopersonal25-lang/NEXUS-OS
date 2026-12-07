# NEXUS OS — prototipo 2.1

**NEXUS OS** es un prototipo de distribución Linux ligera basado en Ubuntu 24.04 LTS y XFCE.

## Novedades de 2.1
- **NEXUS Calculator**, calculadora local con evaluación aritmética restringida mediante AST; no ejecuta código arbitrario.
- **NEXUS Calendar**, calendario mensual local sin conexión.
- **NEXUS Processes**, consulta procesos desde `/proc` en modo solo lectura; no permite finalizarlos.

## Novedades de 2.0
- **NEXUS Hub**, lanzador central con búsqueda instantánea, filtros por categoría y acceso a las aplicaciones disponibles. Los accesos no instalados aparecen deshabilitados.
- El instalador configura el fondo XFCE comprobando si la propiedad ya existe, evitando recrearla en cada ejecución.

## Novedades de 1.9
- **NEXUS Network**, diagnóstico local de interfaces, direcciones y rutas; no modifica conexiones.

## Novedades de 1.8
- **NEXUS Power**, lectura de información disponible de batería y alimentación desde `/sys/class/power_supply`; no cambia perfiles.

## Novedades de 1.7
- **NEXUS Backup**, creación de archivos ZIP a partir de una carpeta elegida y verificación de integridad. No borra ni mueve originales.

## Novedades de 1.6
- **NEXUS Notes**, editor local de notas con guardado persistente en el perfil del usuario.

## Novedades de 1.5
- **NEXUS Notifications Center**, bandeja local con creación manual de avisos, estado leído/no leído, eliminación e historial persistente limitado a 200 entradas. No intercepta notificaciones del sistema ni ejecuta un daemon.

## Novedades de 1.4
- **NEXUS Security Center**, resumen local de solo lectura: estado de UFW, actualizaciones simuladas de APT, presencia de unattended-upgrades y permisos básicos de la carpeta personal y claves SSH. No activa el firewall, no cambia permisos ni instala actualizaciones.

## Novedades de 1.3
- **NEXUS Files 2.0**, explorador mejorado con accesos laterales a carpetas frecuentes, selector Lista/Cuadrícula, búsqueda local, apertura de archivos, creación de carpetas e información detallada del elemento seleccionado.

## Novedades de 1.2
- **NEXUS Personalization**, panel para elegir cuatro paletas de color y tres fondos SVG. Aplica cambios GTK y fondo XFCE en el usuario actual, sin permisos root. Guarda una copia de seguridad del tema GTK anterior si existe.

## Novedades de 1.1
- **NEXUS App Center**, catálogo curado con búsqueda, categorías y detección de paquetes instalados. Las instalaciones se ejecutan únicamente tras confirmación explícita y autorización del sistema con `pkexec` + APT. Requiere conexión y repositorios APT configurados.

## Novedades de 1.0
- **NEXUS Diagnostics**, herramienta de diagnóstico de solo lectura: revisa sesión XFCE, utilidades disponibles, CPU, memoria, arquitectura y espacio libre. No cambia configuraciones ni requiere permisos de administrador.
- **NEXUS System Monitor**, panel local con uso de CPU, memoria RAM, almacenamiento raíz, arquitectura, kernel y entorno de escritorio. Actualiza cada dos segundos solo mientras está abierto; no ejecuta servicios en segundo plano.
- Tema GTK 3 oscuro azul/violeta y fondo NEXUS.
- Centro de bienvenida local y acceso al menú nativo de XFCE.
- **NEXUS Files**, explorador liviano opcional hecho con Python + Tkinter, con favoritos, vistas y panel de información.
- **NEXUS Control Center**, panel local para abrir ajustes de apariencia, pantalla, teclado, sonido, archivos y terminal, y consultar datos básicos del equipo.
- **NEXUS Login Preview**, maqueta visual local de la futura pantalla de inicio de sesión. No autentica usuarios ni modifica LightDM/GDM.
- **NEXUS Dock**, barra independiente con accesos a Archivos, Bienvenida, Configuración y Terminal.
- Si `wmctrl` está disponible, el Dock muestra ventanas abiertas y permite activarlas. Sin `wmctrl`, los accesos rápidos siguen funcionando.
- Tkinter es opcional. Si no está disponible, se usa Thunar y no se crea el acceso al Dock.
- El Dock solo consulta ventanas mientras está abierto; no instala servicios ni se inicia automáticamente.
- El panel original de XFCE no se reemplaza ni se sobrescribe.

## Campaña de 100 actualizaciones
El archivo [ROADMAP-100.md](ROADMAP-100.md) contiene 100 objetivos organizados por áreas. Las casillas indican trabajo pendiente y solo deben marcarse cuando exista implementación y validación.

## Estado real
La versión 2.1 incorpora NEXUS Hub, Calculator, Calendar y Processes, un lanzador central con búsqueda y filtros, además de personalizar XFCE y agregar pequeñas aplicaciones de escritorio. **No es todavía una ISO booteable ni un sistema operativo independiente**. El menú y el panel del sistema siguen siendo los de XFCE. No instala un kernel propio, no reemplaza Windows y no modifica particiones.

## Requisitos
- Ubuntu 24.04 de 64 bits con XFCE completo.
- `xfconf-query` y `xfce4-popup-applicationsmenu`.
- Python 3 y Tkinter para NEXUS Files, NEXUS Dock, NEXUS Control Center, NEXUS System Monitor, NEXUS Diagnostics, NEXUS App Center, NEXUS Personalization y NEXUS Security Center, Notifications Center, Notes, Backup, Power y Network.
- `wmctrl` opcional para el selector de ventanas.
- Usuario normal (no root).

Probalo primero en una máquina virtual o equipo de prueba, no en Windows ni en tu PC principal.

## Instalación
1. Descargá el repositorio completo en Ubuntu 24.04 con XFCE.
2. Abrí una terminal dentro de la carpeta y ejecutá:
```bash
chmod +x install.sh
./install.sh
```
3. Confirmá con `s`.
4. Buscá **NEXUS Hub** para acceder a las herramientas, o abrí **NEXUS Files**, **NEXUS Notes**, **NEXUS Backup**, **NEXUS Power** y las demás herramientas en Aplicaciones. Si Tkinter no está disponible, el acceso no se crea.

El instalador copia archivos a tu carpeta personal, crea accesos locales y cambia el fondo XFCE. No instala paquetes durante la configuración. NEXUS App Center puede instalar los paquetes seleccionados únicamente tras confirmación y autorización del sistema. No modifica particiones.

## Archivos principales
- `install.sh`: instalador.
- `desktop/nexus-files.py`: explorador de archivos.
- `desktop/nexus-control-center.py`: panel de control ligero con Tkinter.
- `desktop/nexus-system-monitor.py`: monitor local de CPU, RAM, disco y sistema.
- `desktop/nexus-diagnostics.py`: comprobaciones locales de solo lectura.
- `desktop/nexus-app-center.py`: catálogo curado de aplicaciones e instalación APT confirmada.
- `desktop/nexus-personalization.py`: paletas GTK y fondos para XFCE.
- `desktop/nexus-login-preview.html`: concepto visual de inicio de sesión, sin autenticación.
- `desktop/nexus-dock.py`: barra de accesos y selector opcional de ventanas.
- `desktop/welcome.html`: centro de bienvenida.
- `config/gtk-3.0/gtk.css`: tema GTK.
- `assets/nexus-wallpaper.svg`: fondo.
- `.github/workflows/validate.yml`: validación automática.

## Próximas etapas
1. Integrar componentes nativos de XFCE sin romper la configuración existente.
2. Ampliar aplicaciones NEXUS manteniendo bajo consumo.
3. Probar compatibilidad visual y funcional en máquinas virtuales.
4. Preparar una ISO reproducible en la nube y verificar su arranque antes de publicarla.
