# L26-incidente · Máquina de estados y simulación

**Objetivo medible:** reproducir oráculo del escenario positivo y negativo; distinguir entorno y límite. [Capítulo de mecanismo](../36-incidentes-runbook.md).

## Preparar
Desde carpeta de módulo; Python 3.12 y dependencias indicadas. Sin datos personales, secretos reales ni red externa. Para staging, sólo VM propia aislada y autorización documentada. No reutilizar directorio de producción.

## Ejecutar
~~~bash
python3 -m unittest discover -s tests -k test_incident -v
~~~

## Interpretar resultados

**Oráculo:** triaged->contained candidato con dueño; saltos y dueño vacío HOLD.

No impide acciones de emergencia ni calcula plazo legal; tabletop separado.

## Extensión de práctica
Dibuja ruta paralela ANCI/cliente/privacidad, sin enviar reportes.

## Evidencia y recuperación
Registrar versión/commit, comando, parámetros ficticios, salida, resultado y limitación; no copiar tokens ni credenciales. Las pruebas automáticas limpian temporales; detener servicios de staging según runbook. Si falla, no elevar permisos ni desactivar validaciones para obtener verde: diagnosticar, corregir y retest. La conformidad y release siguen bajo revisión humana.
