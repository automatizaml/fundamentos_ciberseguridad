# L32-dr-staging · DR y entrega empresarial

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../35-bia-rto-rpo.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
**Estado:** NO_EJECUTADO. Requisitos de staging, no comandos de producción. Ver [runbooks](../README.md#runbooks).

## Interpretar resultados

**Oráculo:** backup motor/objetos/KMS, evidencia, RTO/RPO real, autorización, gate HOLD si falta.

Ejercicio de mesa y sandbox propio. No iniciar reporte ni restaurar producción. Adaptar runbooks 04–07 a servicios; pruebas legales pendientes.

## Extensión de práctica
Simula dependencia de KMS no disponible y decide recuperación sin abrir servicio.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
