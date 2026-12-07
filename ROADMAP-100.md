# NEXUS OS — Campaña de 100 actualizaciones

Este documento organiza 100 mejoras concretas. Una casilla solo se marca cuando el cambio está implementado y validado; las funciones de instalación, recuperación e ISO requieren pruebas específicas antes de considerarse terminadas.

**Estado de campaña:** base 2.0 en desarrollo. Las casillas siguientes son objetivos, no funciones ya entregadas.

## Escritorio y experiencia
- [ ] 001. Panel de inicio NEXUS con búsqueda global de herramientas
- [ ] 002. Menú de aplicaciones por categorías y accesos recientes
- [ ] 003. Favoritos configurables para aplicaciones
- [ ] 004. Accesos rápidos configurables del escritorio
- [ ] 005. Selector de fondos con vista previa
- [ ] 006. Selector de paletas con contraste comprobado
- [ ] 007. Perfiles visuales claro, oscuro y automático
- [ ] 008. Atajos de teclado documentados
- [ ] 009. Indicador de sesión y entorno de escritorio
- [ ] 010. Guía de primer inicio interactiva

## Archivos y productividad
- [ ] 011. Favoritos persistentes en NEXUS Files
- [ ] 012. Ordenar archivos por nombre, tipo, tamaño y fecha
- [ ] 013. Filtros por extensión
- [ ] 014. Vista previa de imágenes local
- [ ] 015. Copiar rutas de archivos
- [ ] 016. Renombrado seguro con confirmación
- [ ] 017. Papelera con integración XDG
- [ ] 018. Editor de texto liviano
- [ ] 019. Notas con búsqueda y etiquetas
- [ ] 020. Exportación e importación de notas

## Seguridad y privacidad
- [ ] 021. Resumen de actualizaciones disponibles
- [ ] 022. Comprobación ampliada de permisos SSH
- [ ] 023. Estado de firewall con explicación de riesgos
- [ ] 024. Comprobación de cifrado de disco disponible
- [ ] 025. Revisión de aplicaciones de inicio
- [ ] 026. Panel de privacidad de archivos recientes
- [ ] 027. Accesos a bloqueo de pantalla
- [ ] 028. Guía de contraseñas y cuentas locales
- [ ] 029. Registro local de acciones administrativas
- [ ] 030. Pruebas de seguridad automatizadas sin privilegios

## Rendimiento y sistema
- [ ] 031. Monitor de procesos de solo lectura
- [ ] 032. Gráfico histórico de CPU durante la sesión
- [ ] 033. Gráfico histórico de memoria durante la sesión
- [ ] 034. Temperaturas cuando los sensores estén disponibles
- [ ] 035. Información de almacenamiento por punto de montaje
- [ ] 036. Resumen de kernel y paquetes base
- [ ] 037. Comprobación de espacio antes de instalar paquetes
- [ ] 038. Perfil visual de bajo consumo
- [ ] 039. Diagnóstico de servicios lentos
- [ ] 040. Prueba de rendimiento liviana y opcional

## Red y conectividad
- [ ] 041. Resumen de Wi-Fi y Ethernet
- [ ] 042. Estado de conexión y puerta de enlace
- [ ] 043. Diagnóstico DNS bajo demanda
- [ ] 044. Prueba de conectividad bajo demanda
- [ ] 045. Detalles de interfaces de red
- [ ] 046. Historial local de redes conocidas sin mostrar claves
- [ ] 047. Indicador de conexión medida cuando esté disponible
- [ ] 048. Acceso a configuración de NetworkManager
- [ ] 049. Exportar informe de red sin datos secretos
- [ ] 050. Pruebas de red con límites de tiempo

## Copias y recuperación
- [ ] 051. Programación opcional de copias locales
- [ ] 052. Selección de múltiples carpetas
- [ ] 053. Exclusiones configurables
- [ ] 054. Verificación SHA-256 de archivos respaldados
- [ ] 055. Manifiesto de contenido de cada copia
- [ ] 056. Rotación configurable de copias antiguas
- [ ] 057. Restauración en carpeta aislada por defecto
- [ ] 058. Vista previa de archivos a restaurar
- [ ] 059. Detección de espacio insuficiente
- [ ] 060. Exportación de registro de respaldo

## Instalación y configuración
- [ ] 061. Asistente gráfico de configuración de usuario
- [ ] 062. Modo de instalación sin conexión
- [ ] 063. Detección de dependencias opcionales
- [ ] 064. Verificación de integridad de archivos del proyecto
- [ ] 065. Desinstalador de archivos NEXUS del usuario
- [ ] 066. Restauración de tema GTK anterior
- [ ] 067. Comprobación de compatibilidad XFCE
- [ ] 068. Detección de arquitectura x86_64 y ARM64
- [ ] 069. Configuración de idioma y región
- [ ] 070. Informe final de instalación

## Accesibilidad e idiomas
- [ ] 071. Escalado de tamaño de texto
- [ ] 072. Atajos accesibles para navegación
- [ ] 073. Contraste alto
- [ ] 074. Compatibilidad con lectores de pantalla en controles
- [ ] 075. Interfaz completamente en español
- [ ] 076. Base de traducción para inglés
- [ ] 077. Formato regional de fecha y hora
- [ ] 078. Preferencias de movimiento reducido
- [ ] 079. Indicadores que no dependan solo del color
- [ ] 080. Pruebas de accesibilidad en widgets

## Calidad y pruebas
- [ ] 081. Pruebas unitarias de utilidades comunes
- [ ] 082. Pruebas de seguridad para rutas de archivos
- [ ] 083. Pruebas de persistencia JSON
- [ ] 084. Pruebas de creación y verificación ZIP
- [ ] 085. Validación de lanzadores .desktop
- [ ] 086. Lint básico de Python
- [ ] 087. Pruebas de instalación en usuario temporal
- [ ] 088. Pruebas de actualización desde versión anterior
- [ ] 089. Pruebas en Ubuntu 24.04 XFCE virtualizado
- [ ] 090. Informe de compatibilidad reproducible

## Distribución e ISO
- [ ] 091. Definir paquetes base mínimos de NEXUS
- [ ] 092. Crear configuración reproducible de imagen
- [ ] 093. Construcción automatizada de ISO en GitHub Actions
- [ ] 094. Publicar checksums SHA-256 de la ISO
- [ ] 095. Generar manifiesto de paquetes incluidos
- [ ] 096. Arranque de ISO en máquina virtual automatizada
- [ ] 097. Prueba de modo live sin modificar discos
- [ ] 098. Prueba de instalador en disco virtual descartable
- [ ] 099. Documentar requisitos y limitaciones de hardware
- [ ] 100. Publicar versión candidata solo tras pruebas de arranque

## Reglas de calidad
- Mantener el consumo bajo y evitar servicios residentes innecesarios.
- No ejecutar acciones destructivas sin una confirmación clara.
- No cambiar particiones ni instalar un sistema en el equipo principal durante el desarrollo.
- Validar sintaxis, integración y pruebas automatizadas antes de publicar cada hito.
- No declarar una ISO terminada hasta comprobar su arranque en una máquina virtual.
