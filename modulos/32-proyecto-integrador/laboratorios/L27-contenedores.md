# L27-contenedores · Política YAML estática

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../11-contenedores.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_compose -v
python3 -m unittest discover -s tests -k test_config_parse -v
~~~

## Interpretar resultados

**Oráculo:** sin findings en base; mutaciones detectan publicación API/caps/rootfs/socket/red; YAML parsea.

Inspección parcial no docker daemon ni seguridad efectiva. Postgres override y config se parsean, no validan schema nativo.

## Extensión de práctica
Cambia una copia de compose, espera finding y restáurala. Verifica runtime en staging.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
