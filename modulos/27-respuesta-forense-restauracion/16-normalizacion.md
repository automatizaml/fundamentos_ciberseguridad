# 16. Contrato forense, procedencia y deduplicación

[Índice](README.md) · [Código relacionado](codigo/eventos.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Mismo hecho puede aparecer en proxy, app y SIEM. Cada fuente conserva identidad, locale/timezone, lugar de observación, tipo, estado y relación con activo. Normalizar no perder procedencia. El programa recibe binding de canal registrado, rechaza tenant declarado incompatible y source distinto. Key hash canónico tenant/sensor/event_id; payload hash separado. Si mismo ID se reenvía con contenido distinto, conflicto; no overwrite. En realidad epoch/ID sesión también necesarios para fuentes que reinician secuencia. No confiar en tenant o request_id de cliente sin backend autenticado.

El resultado conserva t UTC, received UTC, kind,outcome, sensor, asset, key y hash; no cuerpo ni PII. Hash de evento incluye campos brutos, lo que no preserva raw ni permite reconstruir; conservar raw mínimo sólo bajo política autorizada y referencia de evidencia cuando necesario, con control de acceso. No suponer que hash anonimiza contenido predecible. La función request_id copia cadena válida por tipo, no asegura que se emita por proxy confiable; contrato externo y test de aplicación deben garantizarlo.

Ejemplo evento e1 a denegado, repetido idéntico, luego allowed con mismo id; primero válido, dup y conflicto. Tenant b mismo id no se mezcla. Entrada anunciando tenant b por canal a se rechaza. Al reconstruir cronología explicar cada evento omitido y por qué. Si falta la fuente app, no derivar derecho de documento desde status HTTP.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con eventos.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R844 — [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final). Gestión de logs, conceptos.
