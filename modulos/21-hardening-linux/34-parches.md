# 34. Actualizaciones de seguridad, unattended-upgrades, reboot y retest

[Índice](README.md) · [Anterior](33-paquetes.md) · [Siguiente](35-journal.md)

### Actualizar sin sustituir gestión de cambio

En Ubuntu/Debian, unattended-upgrades puede automatizar ciertos orígenes y políticas de seguridad según versión/configuración; revisar qué suites se permiten, logs, paquetes retenidos, reinicio y ventanas. Automatizar parches de seguridad reduce tiempo de exposición, pero puede reiniciar servicios o cambiar dependencias; no habilitar reboot automático sin entender continuidad (DB, firma, cola). Un servidor de producción debe tener copias y restore comprobados, acceso consola, healthchecks y responsable. Parches críticos se priorizan con exposición/impacto y avisos, no sólo CVSS; módulo 15. EOL requiere migración o soporte apropiado; no asumir cobertura por estar "LTS".

Proceso: (1) identificar aviso y versión distro/paquete; (2) inventariar instalación y runtime; (3) revisar cambios y dependencias, simular plan cuando herramienta y cache autorizados; (4) preflight de backup, consola y capacidad; (5) cambio en staging y caso positivo/negativo; (6) ventana aprobada y rollout gradual; (7) reinicio/recarga según necesidad; (8) verificar versión efectiva, health y seguridad, incidentes y rollback. No usar apt update o upgrade en aula; tampoco consultar feeds externos desde fixture. Si parche falla, rollback de release/servicio según plan y riesgo residual; no volver a vulnerabilidad sin mitigación y decisión del propietario.

Parche.py (parches.py) distingue corregido no conocido PENDIENTE, no instalado APLICAR_EN_VENTANA, aplicado pero reinicio REINICIO_PENDIENTE, retest pendiente, verificado local. Son estados declarados, no resultado de scanner. En Ubuntu archivo/señal reboot-required puede orientar según herramientas, no garantía universal de todo componente; comparar uname -r y versiones instaladas, reinicio coordinado, procesos con libs antiguas y dependencias. Livepatch si disponible cubre casos específicos, no sustituye todos upgrades/reboots; verificar cobertura y licencia/servicio. No se hizo reboot ni actualización.

**Pregunta:** git de aplicación muestra nueva revisión pero runtime corre código anterior. Análogo a paquete instalado vs ejecución: evidencia debe identificar proceso/versión efectiva y retest.

## Práctica y comprobación

Realiza el [laboratorio 30](laboratorios/30-parches.md) con [código original](codigo/parches.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R495, R496, R497 en [referencias](../../docs/referencias.md).
