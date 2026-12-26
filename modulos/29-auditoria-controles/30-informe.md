# 30. Informe ejecutivo, informe técnico y evidencias

[Índice](README.md)

**Objetivo: adaptar mensajes a roles sin diluir incertidumbre.**

## Desarrollo

Informe ejecutivo: objetivo, alcance, periodo, principales hallazgos y riesgos, cobertura, prioridades y decisiones. Mostrar 33,3% PASS de aplicables y 66,7% conclusive en ejemplo, no esconder PARTIAL/UNKNOWN. No presentar seguridad total ni certificación. Informe técnico: criterios versionados, método, prueba expected/observed, referencia, reproducibilidad, límites, impacto potencial, recomendación, dueño, retest. No pegar logs íntegros, tokens, PDFs ni datos personales; guardar expediente restringido. 

Una conclusión de auditoría debe mencionar exclusiones (p. ej. IdP, PG RLS nativo, storage y ransomware no evaluados), fecha, versiones y condiciones. Si la organización cambia release, informe no certifica nueva versión. Evitar ranking de sistemas con criterios diferentes. 

Ejemplo de resumen: «En 6 criterios ficticios, 2 pasan, 2 fallan, 1 parcial y 1 desconocido. Tres críticos no pasan. Recuperación SQLite local correcta, pero independencia, revocación y upload gate pendientes/fallidos. HOLD antes de revisar owner». No inferir incidentes reales.

## Práctica y referencias

Ejercicio: redactar informe ejecutivo de una página y un hallazgo usando plantilla. Referencia NIST 53A y CSF Profiles.

[Fuentes oficiales](referencia/fuentes.md).
