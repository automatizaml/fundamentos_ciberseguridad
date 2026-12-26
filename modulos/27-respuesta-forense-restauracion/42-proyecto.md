# 42. Proyecto integrador: expediente, evidencia y restauración

[Índice](README.md) · [Código relacionado](codigo/integrador.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Escenario ficticio: SIEM alerta de denegación, FIM y fallo de health en servicio documental. Entradas proxy/app/host dos tenants, duplicado, conflicto y JSON inválido. Realizar triage, scope, timeline, correlación, hipótesis y propuesta. En temp, crear source.bin y copiar a evidence.bin, manifest y custody head, analizar imagen LAB27IMG, explicar límites de metadata/volatilidad. Comprobar parser Windows/Linux ficticio y fuente cloud sin API. No recolectar estado real.

Ejecutar integrador: entradas9, nuevos5, duplicate1, conflict1, rejected2; tenant a cuatro filas, asociación1, hipótesis insuficiente, P2 review/gap, restore SQLite válido con tres filas y gate HOLD. Extendiendo, reconstruir estado lógico por replay, rollback si segmento incompleto, backup TAR de archivos propios y reconciliar DB/objetos por tenant. Identificar una falla crítica de aislamiento de forma negativa, calcular RPO/RTO hipotéticos y documentar aceptación pendiente. El modelo de restore_disk comprueba archivo SQLite WAL en temp y punto anterior; no PostgreSQL/SQLServer.

Entregables: expediente, inventario/alcance, decision log, custodia, manifest/artefactos propios, timeline con UTC/incertidumbre, hipótesis, propuesta tabletop, restore y test, reporte interno/externo borrador sin enviar, plan mejora. Usar plantillas y evaluación. Gate local y staging: no producción ni certificación legal. El siguiente módulo profundiza en análisis defensivo de malware/ransomware con artefactos inocuos.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con integrador.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
