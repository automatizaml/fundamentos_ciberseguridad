# Lección 27 — STIX 2.1: SDO, SCO, SRO, Bundle, pattern y tiempo

[Índice](README.md) · [Anterior](26-tlp.md) · [Siguiente](28-taxii.md)

## Desarrollo técnico

STIX es modelo de representación de inteligencia. SDO (objetos de dominio como Indicator, Malware, Threat Actor, Observed Data), SCO (cyber-observable como archivo, IP o dominio), SRO (relación o sighting) conectan información. Bundle agrupa objetos, no prueba autorización ni orden semántico; ID, spec_version, created/modified cuando corresponda, markings/revoked y referencias. Indicator describe patrón, no evento confirmado; Observed Data refiere observables, no necesariamente malicioso; Sighting registra observación. Un objeto puede tener versiones por modified; revoked informa retiro, no borrar historial. No inventar IDs de actores reales.

Ejemplo de patrón sólo hash de documento ficticio:
~~~text
[file:hashes.'SHA-256' = '<64 hex del fixture>']
~~~
El programa stix.py valida un subconjunto de Indicator 2.1: set de campos, UUID v4, tiempos UTC, pattern_type=stix, revoked booleano y regex exacta hash. Valores ficticios y hash producido localmente. No soporta grammar completa de patrones, refs, arrays, bundle, extensions, marking, confidence, UUID semántica completa ni validador oficial. No es parser de payload arbitrario. Contrasta error de tipo, patrón, expiración e ID. En real valida schema/especificación, restricciones referenciales y versión del parser antes de ingestión, no interpreta pattern como SQL o código. Contenido de indicador no ejecutable, nunca eval. Identidad de objeto conceptual distinta de evento; si se observa match, generar registro de sighting con scope y evidencia separada. No transferir muestra privada a tercero.

## Práctica y evidencia

- [Laboratorio 20: stix](laboratorios/20-stix.md) · [Código](codigo/stix.py)
- [Laboratorio 18: indicadores](laboratorios/18-indicadores.md) · [Código](codigo/indicadores.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R774 en el [catálogo de fuentes](../../docs/referencias.md).
