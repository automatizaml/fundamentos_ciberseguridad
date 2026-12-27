# L28-cadena · Manifiesto y firma Ed25519

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../39-manifiesto-y-firma-release.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_supply -v
python3 -m app.supply
~~~

## Interpretar resultados

**Oráculo:** manifiesto estable, cambio detectado, key equivocada no verifica, directorio .lab32 excluido.

Firma efímera y paquetes observados, no SBOM formal ni release firmado de confianza.

## Extensión de práctica
Modifica copia sintética de fuente y compara manifest; no publiques llaves.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
