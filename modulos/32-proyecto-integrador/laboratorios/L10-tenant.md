# L10-tenant · Aislamiento entre empresas

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../18-autorizacion.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k cross_tenant_read -v
python3 -m unittest discover -s tests -k cross_tenant_update -v
python3 -m unittest discover -s tests -k tenant_body_forbidden -v
python3 -m unittest discover -s tests -k tenant_header_ignored -v
~~~

## Interpretar resultados

**Oráculo:** B no lee/escribe A 404; campo tenant body 422; header no cambia actor.

La política deriva tenant de sesión y aplica clave compuesta; roles y permisos se prueban juntos.

## Extensión de práctica
Añade positivo B leyendo su propio doc para evitar test trivial que bloquee todo.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
