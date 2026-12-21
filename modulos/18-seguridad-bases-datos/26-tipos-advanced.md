# 18.26 — Tipos PostgreSQL avanzados: JSONB, arrays, búsqueda, particiones y UPSERT

[Índice](README.md) · [Plantillas](README.md#plantillas) y [laboratorio integrador](laboratorios/X-integrador.md).

**Objetivo:** Identificar los límites de la arquitectura y diseñar controles y casos de aceptación específicos, distinguiendo evidencia y propuesta.

Una base documental usa estructuras más allá de tablas simples. JSONB permite representaciones flexibles, pero la flexibilidad no elimina reglas: valida forma y tipos mediante constraints útiles y contrato de aplicación, limita tamaño/profundidad y no almacenes secretos sin finalidad. Un JSON enviado a SQL es un valor enlazado, no expresión SQL. Operadores JSON y path pueden ser expresiones definidas por el programa; evitar aceptar expresiones de consulta arbitrarias. Las claves de seguridad más importantes (tenant, identificador, estado, versión) merecen columnas tipadas, NOT NULL, índices y FK, en vez de permanecer sólo en documentos JSON anidados.

Arrays: para filtros de ids, un array tipado enlazado y un operador fijo permite expresar conjunto sin interpolar. Diferencia vacío, NULL y elemento NULL; documentar cómo se interpreta cada uno. IN de una lista construida por el ORM puede compilar argumentos seguros, pero limitar cardinalidad y no elegir el operador por texto libre. Tipos rangos temporales y exclusion constraints pueden modelar vigencia sin solapamiento según reglas del negocio; probar también zona horaria y límites inclusivos/exclusivos. El motor no deduce qué empresa puede consultar un valor, aunque el tipo sea UUID.

Full-text search: materializar o generar un tsvector apropiado y usar funciones de consulta con valores enlazados; definir diccionario, idioma y semántica de búsqueda. FTS no es permiso de acceso. Los triggers de indexación y diccionarios/extensiones requieren privilegios y revisión; no devolver snippets de documentos no autorizados. Los índices GIN y GiST requieren considerar tamaño y escrituras, igual que extensiones vectoriales. Un índice global puede contener datos de muchas empresas; la política de lectura y la posibilidad de acceso físico requieren fronteras separadas.

Particionar puede ayudar a organización y mantenimiento, no es automáticamente aislamiento por tenant. En una tabla particionada, revisar la clave de partición, constraints y políticas a través del padre. Evitar conceder permisos directos a particiones que no satisfacen el mismo contrato. Una PK/UNIQUE declarada en tabla particionada tiene restricciones de diseño relacionadas con clave de partición; examinar semántica conforme a versión y producto. No usar nombres dinámicos de particiones proporcionados por cliente; el planificador puede seleccionar particiones con predicados fijos. La partición tampoco independiza backups, WAL o superusuarios.

UPSERT (INSERT ... ON CONFLICT) decide entre crear y resolver conflicto. La clave arbitra unicidad, por eso hacer explícita la regla de tenant. Una combinación errónea de unicidad global y update puede generar conflictos entre empresas o errores informativos; RLS y permisos siguen siendo aplicables (incluida parte UPDATE cuando corresponde), y el contrato de idempotencia debe especificar si reintento con datos divergentes se rechaza o retorna resultado anterior. No actualizar tenant ni datos firmados para "resolver" cualquier conflicto. Un UPDATE condicional puede devolver cero; no reintentar ciegamente.

**Planea pruebas:** JSON demasiado grande rechazado por contrato, lista vacía no devuelve todos los registros, RAG FTS conserva ACL, upsert sólo en ámbito, consulta por padre/partición y ausencia de grants directos. Son propuestas de diseño, no ensayos ejecutados de JSONB/GIN/pgvector/particiones en este entorno.

## Referencias

R295, R299, R304, R324; consultar [fuentes primarias y versiones](../../docs/referencias.md).
