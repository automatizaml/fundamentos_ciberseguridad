# L21-auditoria · Cadena HMAC

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../29-auditoria-y-ancla.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k audit_chain_and_tamper -v
~~~

## Interpretar resultados

**Oráculo:** cadena verifica; cambiar event de fixture dispara ValueError.

Audit_check retorna anclas observadas; no prueba completitud sin ancla externa.

## Extensión de práctica
Explica caso de truncamiento válido y diseña comparación con ancla previamente conservada.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
