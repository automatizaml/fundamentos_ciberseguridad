# Anexo E — Recetas de diagnóstico

[Índice](../README.md)

Recetas defensivas para delimitar la causa, no comandos de cambio sobre sistemas existentes. PG01/02/03 son los scripts nativos **no ejecutados** en esta edición. Validar hipótesis en fixtures y staging propio separado.

| Síntoma | Lección/lab | Comprobar |
|---|---|---|
| La consulta falla con título apostrofado | 02/B | Revisar parámetros del driver, no sustituir comillas manualmente. |
| Una búsqueda porcentual devuelve de más | 04/D | Distinguir patrón LIKE de sintaxis SQL; comprobar ESCAPE. |
| El usuario puede pedir columnas inesperadas | 03/C | Mapear opciones a lista fija; no aceptar identificador libre. |
| Filtro vacío abre todos los clientes | 03/C | Conservar tenant obligatorio y política de lista vacía. |
| id 1 aparece en dos empresas | 05/E | Usar par tenant,id y resolver autoridad. |
| Se confía en tenant de URL | 06/F | Resolver membresía del actor antes de consultar. |
| Lector puede firmar | 06/F | Revisar permiso de operación y estado, no sólo SELECT. |
| Usuario revocado conserva acceso al job | 06/F | Reevaluar identidad y recurso al consumir. |
| Rol runtime es propietario | 07/G | Separar owner/migrator/runtime y revisar membresías. |
| RLS parece no filtrar | 08/H/PG01 | Verificar rol efectivo, TABLE RLS, FORCE, BYPASSRLS y grants. |
| Permisiva adicional amplía filas | 08/H | Recalcular OR y AND restrictivo; comprobar negativos. |
| INSERT admite tenant ajeno | 08/H/PG01 | WITH CHECK y ACL; prueba por rol. |
| UPDATE cambia tenant | 08/H/PG01 | WITH CHECK y permiso UPDATE de esa columna; evitar grants amplios. |
| TRUNCATE permitido | 07/G/PG01 | RLS no filtra TRUNCATE, revisar ACL efectiva. |
| RLS sin política aplicable | 08/H/PG01 | Esperar deny de filas bajo rol no privilegiado. |
| A ve empresa anterior del pool | 09/I/PG02 | Transacción/contexto local; repetir después de rollback/commit. |
| Contexto vacío | 09/I/PG02 | Tratar NULL y cadena vacía como sin autorización. |
| GUC elegido por cliente | 09/I | No considerarlo autenticación; usar autoridad de aplicación o rol dedicado. |
| FK simple permite hijo ajeno | 10/J | PK/UNIQUE y FK compuestas; prueba recurso exclusivo B. |
| Error de unicidad revela dato ajeno | 10/J/23/W | Acotar unicidad por tenant si negocio lo permite; mapear error. |
| Firma sin evento | 11/K | Integrar ambos cambios en transacción. |
| Reintento duplica cambio | 11/K | Versionado, idempotencia y evento único; verificar commit. |
| Conflicto tras leer versión | 12/L | CAS y recarga; no sobrescribir. |
| Deadlock o 40001 | 12/L/23/W | Rollback y retry de unidad completa con límite. |
| Pool lleno | 15/O/18/R | Medir espera de checkout, conexiones globales y transacciones largas. |
| Vista muestra más filas | 13/M/PG01 | Revisar owner y security_invoker, verificar rol real. |
| Objeto ORM trae nota privada | 14/N | DTO explícito y proyección SQL; no serializar entidad completa. |
| Odoo SQL directo tiene más datos | 14/N | Reglas ORM no se ejecutan en SQL directo; acotar cuenta/proyección. |
| TLS se activa pero no valida nombre | 15/O | Revisar verify-full, CA y nombre; probar en staging propio. |
| HBA parece ignorar regla posterior | 15/O | Comprobar primera coincidencia y configuración aplicada. |
| Credencial .env expuesta | 15/O | Rotar/revocar bajo procedimiento y revisar accesos, no reproducir secreto. |
| Función tiene EXECUTE público | 16/P/PG03 | Revisar ACL existentes y defaults del creador. |
| search_path incluye espacio escribible | 16/P | Nombres cualificados, esquemas confiables, pg_temp al final cuando corresponde. |
| Logs contienen títulos o valores | 17/Q | Redactar y revisar parámetros; no copiar registros privados. |
| LIMIT pequeño pero latencia alta | 18/R | Plan/costo, cardinalidad y espera; LIMIT no acota todo el trabajo. |
| Query lenta por transacción idle | 12/L/18/R | Diagnosticar snapshot/locks; aplicar límites por rol según carga. |
| Backup existe pero restore no probado | 19/S | Restaurar copia aislada y comprobar integridad/roles/RLS. |
| RPO medido sólo por copia lógica | 19/S | Determinar punto recuperable, WAL/retención y dependencia de llaves. |
| Fallo al agregar columna | 20/T | Rollback si DDL transaccional; comprobar estado y compatibilidad. |
| Índice concurrente falla | 20/T | Revisar estado de índice y plan de migración, no asumir rollback global. |
| RAG recupera fragmento no autorizado | 21/U | Filtrar por ámbito y ACL antes de entregar texto, revalidar. |
| RAG falla recall tras filtro | 21/U | Evaluar plan de ANN y candidatos sin ampliar autorización. |
| Reporte de grupo de una persona | 22/V | Supresión, dimensiones autorizadas y análisis de diferencias. |
| Se desconoce si commit ocurrió | 23/W | Reconciliar con clave idempotente antes de repetir. |
| PG real no instalado | 24/X/25 | Mantener NO_EJECUTADO; ejecutar complemento nativo en entorno propio. |
| Suite local verde, gate pendiente | 24/X | No promover sin evidencia de cinco controles externos pendientes. |
| JSONB contiene tenant sin clave | 26 | Tenant como columna tipada y FK; validar JSON por contrato. |
| Tabla particionada tiene GRANT directo | 26 | Revisar accesos por padre y partición, pruebas por rol. |
| Borrado lógico reaparece tras restore | 27 | Conciliar retención, copias, restauración y revocación. |
| Una migración cambia owner sin tests | 28 | Vincular revisión a regresión y verificación de privilegios efectivos. |

**Total: 50 recetas.**
