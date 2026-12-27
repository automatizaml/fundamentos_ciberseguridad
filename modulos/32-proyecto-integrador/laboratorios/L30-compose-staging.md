# L30-compose-staging · Compose/Nginx/Prometheus nativos

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../11-contenedores.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
**Estado:** NO_EJECUTADO. Requisitos de staging, no comandos de producción. Ver [runbooks](../README.md#runbooks).

## Interpretar resultados

**Oráculo:** edge 8443 loopback, API no publicada, 404 métrica, health y rules comprobados.

Seguir runbook 02. Requiere motor, lock y versiones; no ejecutado aquí. Positivo y negativo del cliente y policy efectiva; inspeccionar límites.

## Extensión de práctica
Simular config inválida en copia privada (no cambiar producción); detener proyecto propio sin borrar volúmenes.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
