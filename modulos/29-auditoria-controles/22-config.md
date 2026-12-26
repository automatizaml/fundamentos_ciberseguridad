# 22. Auditoría de configuración y baseline

[Índice](README.md)

**Objetivo: comparar estado esperado/observado sin confundir archivo con runtime.**

## Desarrollo

Baseline es configuración aprobada y versionada, contextualizada a plataforma y tipo de activo. Un valor observado puede venir de archivo declarativo o runtime; distinguir. Config_diff compara keys esperadas y observado, con tipo estricto; faltante UNKNOWN, discrepancia FAIL, igualdad PASS bajo modelo. No atribuye eficacia de control. Se evalúan clave esperada mfa True observada False, scope coincide, logging falta; diferencia de booleano 1 se rechaza. 

En Linux revisar unidad de servicio y usuario, política de escritura y dependencias; Docker inspección de usuario runtime y mounts; PG roles/RLS; Nginx configuración y HTTP behavior en staging. Ninguno se prueba en infraestructura real de esta unidad. No copiar output de secretos ni configs completas. Confirmar versión, momento de observación y owner. Un cambio aprobado se actualiza baseline con ref independiente, no après-falla oportunista.

## Práctica y referencias

Ejercicio: tres keys y un faltante, justificar UNKNOWN. Referencias CIS v8.1, M21–22.

[Fuentes oficiales](referencia/fuentes.md).
