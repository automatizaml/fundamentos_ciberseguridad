# 13. Manifest, hash y custodia de evidencias

[Índice](README.md)

**Objetivo: diseñar trazabilidad sin publicar información privada.**

## Desarrollo

Hash SHA-256 de bytes y manifest lista de artefactos posibilitan comparación respecto de referencia previa. M29 verifica added/extra/missing/changed de mapas en memoria de máximo 65.536 bytes. Caso a cambió, b falta y c apareció: preservar informe y versión; no recalcular esperado para aprobar. Integridad no equivale a procedencia.

Un ledger encadena registro, secuencia y hash anterior. Head independiente permite detectar modificación o truncamiento; si todo, incluido anclaje, está bajo actor no confiable, puede reescribirse. Demo chain crea dos estados de expediente, verifica head, luego truncamiento. Custodia formal necesita personas, acceso, timestamps, autoridad y almacenamiento protegido; no certificado por Python.

Separar evidencia original, copia de trabajo y salida minimizada. Un informe público no debe contener tokens, documentos, datos de personas ni rutas privadas. El modelo minimize sólo allowlist de cadenas cortas; no garantiza anonimización (una cadena permitida puede contener PII). Autoridad y revisión de contenido fundamentales.

## Práctica y referencias

Ejercicio: alterar registro sintético, verificar false, quitar dato secreto ficticio de proyección. Referencias 53A, M10/M27.

[Fuentes oficiales](referencia/fuentes.md).
