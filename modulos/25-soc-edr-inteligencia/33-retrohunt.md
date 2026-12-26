# Lección 33 — Retrospective hunting, indicadores tardíos y ventanas de observación

[Índice](README.md) · [Anterior](32-epss.md) · [Siguiente](34-deteccion-codigo.md)

## Desarrollo técnico

Un indicador nuevo puede motivar consulta histórica dentro de retención autorizada. No confundir valid_from de indicador con periodo de actividad observada, ni ingest date con occurrence. Para una ventana reproducible usa [start,end), UTC y timezone explícita. Si se extiende consulta incremental, borde medio abierto evita doble conteo (el motor puede tener semántica distinta; ajustar). tiempo.py incluye event t10 y15 en [10,20), excluye t0 y20. No consulta datos históricos. En real deduplicar y registrar source/version, lag/availability, permission scope y tiempos exactos. Si indicador se revocó hoy, revisar justificación histórica; no borrar hallazgo ni inferir que match antiguo era verdadero.

Ejemplo: documento ficticio hash señalado nuevo en día D; consulta logs de acceso previamente minimizados y autorizados, no documentos ni endpoints ajenos. Un hash de documento real puede ser privado, no compartir. Correlacionar evento con autorización y workflow; observar bytes no prueba acción. Si no hay histórico por retención, indica UNKNOWN; si source sólo recoge parte tráfico, cobertura limitada. Retrohunt con scope definido no equivale a escaneo, no conectar a dominios/IP del feed. Limitar range, filas, cardinalidad, carga, exportaciones. Generar caso de revisión con evidence refs, no acción automática; si indicador obsoleto o warninglist, revisar fuente. Programar lookback y checkpoint en función de política y costo. Triage retest y evaluación de FP.

## Práctica y evidencia

- [Laboratorio 24: tiempo](laboratorios/24-tiempo.md) · [Código](codigo/tiempo.py)
- [Laboratorio 18: indicadores](laboratorios/18-indicadores.md) · [Código](codigo/indicadores.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R763, R774, R775 en el [catálogo de fuentes](../../docs/referencias.md).
