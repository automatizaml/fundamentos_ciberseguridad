# 10. Evidencia técnica, cadena de custodia y minimización

## Objetivos

Crear paquetes de evidencia verificables, distinguir digest de autenticidad, registrar contexto y retención, separar original, derivado y reporte. Prerrequisito: módulos 09–12.

## 1. Qué debe poder contestar un expediente

¿Qué se observó, quién lo observó, cuándo y en qué objeto/build? ¿Bajo qué autorización y versión de caso? ¿Cuál era el preflight, cuál fue el efecto y cómo se obtuvo la evidencia? ¿Qué se excluyó, qué fue indeterminado y quién puede comprobarlo? Una evidencia mínima es preferible a un dump amplio que contiene secretos o datos personales. Para una prueba de aislamiento no necesitas copiar expedientes: conteo, IDs ficticios, booleans de integridad e historial controlado alcanzan para el caso.

Elementos:

| Campo | Función |
|---|---|
| ID de evaluación/caso/ejecución | trazabilidad y unicidad |
| Asset, build y configuración efectiva | reproducibilidad |
| Fecha/hora y fuente de reloj | orden y contexto, no tiempo certificado |
| Método y versión harness | reproducibilidad |
| Observación y resultado | separar dato de interpretación |
| Digest, tamaño y medio | detectar cambios |
| Responsable y acceso | custodia y control |
| Derivación y retención | uso mínimo y seguridad |

Una cadena de custodia es un registro de posesión, copia y acceso, con tiempos y responsabilidades. El manifiesto de hashes solo detecta cambios respecto de un valor esperado confiable; no demuestra quién creó el original, si es completo o si refleja la realidad. Una persona que altera objeto y manifiesto simultáneamente puede mantener consistencia aparente. Para un sistema real, proteger el manifiesto por firma, almacenamiento inmutable, sello de tiempo o un mecanismo de control independiente. No confundir sello de servicio con autoría. El módulo 12 estudia esos mecanismos.

## 2. Bytes exactos y límites de la serialización

Para una evidencia e_i de bytes exactos, h_i = SHA-256(e_i). El manifiesto incluye identificador, longitud en bytes, digest y contexto. Cambiar incluso un salto de línea altera el digest. Si se redacciona un archivo, la versión derivada tiene hash distinto y la relación se registra; no modificar original silenciosamente. En el curso no se usan originales sensibles. JSON permite distintas representaciones equivalentes; el ejemplo ordena claves, fija separadores y caracteres ASCII bajo un esquema cerrado. No es un estándar general de canonización (ver lección 12.05), sino representación reproducible del fixture.

```text
observación mínima  ──serialización fija──> bytes E1
                                      SHA-256(E1)
E1 + identificador + tamaño + digest ──> manifiesto esperado
                  conjunto exacto y digest ──> verificar
```

Verificar el conjunto exacto importa: comparar únicamente las entradas que están presentes deja pasar faltantes o añadidos. Un paquete de dos evidencias donde una sobra puede representar mezcla de ejecuciones. El modelo [evidencia.py](codigo/evidencia.py) genera una tupla ordenada y compara todo el manifiesto. No lee rutas, no extrae archivos, no recibe archivos externos. Rechaza caracteres fuera del perfil de IDs, datos de tipo incorrecto y campos no permitidos. Una longitud no identifica contenido sin digest; tampoco el hash sustituye clasificación de datos.

## 3. Minimización desde la fuente

Eliminar secretos después de registrar todo es menos fiable que no capturarlos. En una prueba real los cuerpos HTTP, headers, traces y SQL pueden contener tokens, correos, IDs y campos reservados. No recolectamos ninguno: la aplicación de aula produce exclusivamente estados y códigos, más build y caso. El esquema cerrado de ejemplo permite campos caso, build, estado, duración y código, y valida formatos. Esto limita datos accidentales pero un ID válido podría corresponder a una persona real si alguien lo rellena mal; sigue siendo obligatorio usar identificadores sintéticos no correlacionables. Una redacción genérica con expresiones regulares no garantiza eliminación de todos los datos personales.

Para un procedimiento autorizado donde debiera tratarse evidencia real: definir finalidad, acceso mínimo, cifrado, retención y transferencia autorizada. Revisar normativa y contrato, incluyendo protección de datos del módulo legal (02 y futuro 31). No compartir capturas en repositorios públicos, chats no aprobados o tickets amplios. Si llega material inesperado, detener y escalar según RoE. No hacerlo circular.

## 4. Temporalidad y reproducibilidad

Hora UTC con offset evita comparar cadenas ambiguas y registrar relación con zona local. Un reloj correcto a nivel lógico no es tiempo certificado; se documenta fuente y precisión. Las pruebas de aula usan fecha fija para repetibilidad, salvo latencias no utilizadas en conclusión. No se interpreta el día del commit como fecha de cada observación física. Los registros de prueba incluyen sistema, versión y comando ejecutado.

Para comparar hashes reproducibles, usar bytes escritos de forma idéntica; si el archivo tiene líneas CRLF distintas entre plataformas, registrar diferencia en lugar de normalizar silenciosamente. Preservar tanto la representación de evidencia como la especificación del formato. La firma digital del manifiesto podría autenticar la clave que lo firma y no el entorno de captura. Un sistema de evidencias seguro necesita control de origen, IAM, separación de funciones, registro de accesos y política de destrucción autorizada. Ver módulo 12 para firma y preservación.

## 5. Ejemplo de cadena

- Evaluador A crea ejecución LAB13-001, T1, B1, observa falla de cabecera.
- Registra solo metadatos y serializa E-B1-T1.
- Revisor B obtiene objeto y manifiesto por canal de aula; recalcula hash.
- Desarrollador recibe el ticket H1 con síntesis no sensible; no recibe dumps.
- B2 genera E-B2-T1. Ambos objetos se mantienen; cierre vincula evidencia anterior y posterior.
- Entrega el expediente según política, registra revisión y retención. En el curso no hay autenticación de personas ni persistencia real.

**Práctica:** [Laboratorio H](laboratorios/H-evidencia.md). Cambia un byte, elimina entrada, añade entrada y verifica rechazo. Explica por qué regenerar el manifiesto sobre bytes alterados no prueba legitimidad. [Plantilla de evidencia](plantillas/04-evidencia.md). [Siguiente](11-examen.md).
