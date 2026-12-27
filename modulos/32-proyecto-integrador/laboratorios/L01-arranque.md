# L01-arranque · Recorrido integrado

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../13-instalacion-reproducible.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m app.demo
~~~

## Interpretar resultados

**Oráculo:** create 201/read 200/cross 404/intent 200/suppress 204/read_suppressed 404/RESTORE_PENDING.

Sigue demo.py de setup a restore; dibuja transacciones y respuesta. Compara éxito de A con 404 B; explica por qué actor no se elige por header.

## Extensión de práctica
Agrega un segundo propósito hr y pregunta qué cambia en acceso; crea test nuevo, sin documentos reales.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
