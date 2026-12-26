# 15. UTC, desfase de reloj e incertidumbre temporal

[Índice](README.md) · [Código relacionado](codigo/utc.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Los sistemas distribuidos tienen relojes distintos. Una cronología debe preservar timestamp original, zona, precisión, conversión UTC, ingestión, fuente y estimación de desfase. Una hora textual sin zona es ambigua, especialmente cambio horario Chile. RFC3339 permite offset; 09:00-03:00 equivale a 12:00Z en fixture (no afirmar zona Chile todo año). No convertir fechas por país sin saber offset emitido. NTP reduce desviación, no garantiza sincronización exacta ni orden causal.

Modelo interval(t,offset,uncertainty): si sensor estaba adelantado 5 s, corregir t−5s; intervalo [centro−u,centro+u] refleja margen. A antes de B sólo si upper_A < lower_B. Si solapan o tocan, OVERLAP y orden incierto. Ejemplo tA12:00:00 ±60s, tB12:01:00 ±1s solapan; ordenar visualmente no demuestra antecedencia. Con ±1s cada uno, A antes B. Si reloj se ajustó durante ventana, usar estimación por época y fuente, no aplicar constante global. Fuente con hora fecha de ingestión sólo indica observación no ocurrencia.

Registrar timezone normalizada y timestamp original, no sobreescribir. Para causalidad usar IDs de request, transacciones, secuencias de auditoría, dependencias, no tiempo solo. Ejercicio cambia uncertainty, observa frontera; explica cómo una alerta FIM posterior puede ser anterior según reloj.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con utc.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R840 — [RFC 3339 (2002)](https://www.rfc-editor.org/info/rfc3339/). Representación temporal.
- R844 — [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final). Gestión de logs, conceptos.
