# Lección 30 — MISP y OpenCTI: flujos de análisis, relaciones, warninglists y conectores

[Índice](README.md) · [Anterior](29-almacenamiento.md) · [Siguiente](31-kev.md)

## Desarrollo técnico

MISP organiza eventos, atributos, objetos y taxonomías, distribución y correlación según configuración. Warninglists ayudan identificar valores potencialmente benignos (infra común, valores especiales) y reducir FP; una warninglist no prueba benignidad, ni excluye análisis contextual. OpenCTI modela conocimiento y relaciones con CTI, conectores de importación/enriquecimiento/exportación, analistas y markings. No son necesariamente sustitutos directos de SIEM: enriquecen decisiones con datos e hipótesis. Conectores pueden transferir información sensible a terceros; controlar egress, tokens, scope y permisos, configuración de marking y límites; no habilitar por defecto. Verificar edición, versión y compatibilidad/licencia.

Taller conceptual: dos observaciones de hash del mismo fixture, fuente primaria y copia secundaria, mismo objeto; dedup por versión, source relationship preservado; warninglist ficticia sugiere revisar contexto. PIR solicita priorizar acceso no autorizado, indicador no relacionado se clasifica OUT_OF_SCOPE. Enriquecimiento no hace consulta externa en aula; si no hay fuente autorizada, no ejecutar. Diseña colección compartible con TLP y privada con evidencia mínima protegida. Interoperabilidad STIX no asegura mapeo lossless; revisar taxonomías, relaciones, extensión TLP 2, tiempos y revoked. Revisa permisos del conector más crítico: sólo leer/escribir colección necesaria, no acceso global. Evalúa valor por casos relevantes, duplicados, frescura y calidad, no cantidad de indicadores.

## Práctica y evidencia

- [Laboratorio 17: cti](laboratorios/17-cti.md) · [Código](codigo/cti.py)
- [Laboratorio 19: tlp](laboratorios/19-tlp.md) · [Código](codigo/tlp.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R780, R781, R774, R776 en el [catálogo de fuentes](../../docs/referencias.md).
