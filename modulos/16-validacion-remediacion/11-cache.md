# 16.11 — Caché, ámbito y revocación

[Índice](README.md) · [Laboratorio J](laboratorios/J-cache.md)

**Objetivo:** evitar que reutilizar una respuesta invalide el control de acceso.

Una caché explota la reutilización de información previamente calculada. No debe convertir una autorización pasada en una autorización actual. En un SaaS multitenant la misma ruta lógica y el mismo id pueden referirse a recursos diferentes; si la clave de caché no expresa ámbito, una coincidencia no implica equivalencia del contenido.

El modelo Cache usa una clave de siete partes: tenant, sujeto, rol, id, estado, versión y revisión de política. Antes de insertar o devolver título, invoca el predicado de lectura sobre el sujeto y recurso actuales. Si el actor fue desactivado, la comprobación vuelve a denegar aunque exista una coincidencia material con una entrada vieja. Si cambia la versión o la política, la clave ya no coincide. Aun dentro del mismo tenant la clave distingue usuarios.

El modelo usa una identidad y un recurso proporcionados por fixtures confiables de aula. Si se suministra estado desactualizado, el cálculo puede basarse en información vieja; en producción la fuente de autorización y revocación debe ser actual y verificable. Una comprobación de caché correcta no garantiza consistencia de la fuente de identidad.

## Invalidación y versión

invalidar elimina las claves para tenant e id. No basta invalidar "D-1" sin ámbito: podría borrar entradas de B en un cambio de A. A veces una invalidación global es intencional, pero debe diseñarse y auditarse como tal. Una actualización que incrementa versión evita usar la entrada antigua incluso si la invalidación tarda; aun así, los objetos antiguos ocupan memoria hasta ser depurados. La revisión de política forma otro dominio de versión independiente de la versión de documento.

| Condición | ¿Se devuelve "Informe A"? |
|---|---|
| ANA activo, A/D-1 v2, política p1 | sí, si previamente cacheado |
| DANI de B consultando recurso A | no |
| ANA inactivo | no |
| ANA v3 y entrada v2 | no |
| política p2 y entrada p1 | no |

La caché de aula no implementa TTL, servicio distribuido, caché HTTP ni almacenamiento persistente. Un caso HTTP real requiere atención al alcance de cabeceras de caché, intermediarios, autenticación, variaciones, purga y retención; no ignorar efectos indirectos en CDN, motores de búsqueda o workers. Una respuesta con datos sensibles puede requerir no cachearse; no extrapolar este modelo a liquidaciones reales.

**Práctica:** coloca un título de aula, cambia únicamente el estado activo del sujeto y comprueba ausencia de resultado. Compara invalidar A/D-1 y B/D-1. Explica por qué el control se vuelve a evaluar incluso si la clave de caché incluye el rol.

Referencias: R257, R266, R268.
