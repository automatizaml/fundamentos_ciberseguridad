# 18.08 — Row Level Security: álgebra, USING, WITH CHECK, FORCE y casos límite

[Índice](README.md) · [Laboratorio H](laboratorios/H-rls.md) · [Código](codigo/rls.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio H.

## RLS en el motor, no sólo una cláusula WHERE del ORM

RLS añade control por fila cuando está habilitada. Los permisos de tabla siguen siendo necesarios; una política no concede SELECT si la ACL no lo permite. En una tabla habilitada sin política aplicable, el sujeto ordinario no recibe filas (deny by default). Las políticas se asocian a rol/comando; USING restringe filas existentes visibles o elegibles para operaciones; WITH CHECK valida las nuevas filas propuestas para INSERT y UPDATE. Según el comando, pueden intervenir también las políticas de SELECT. El propietario suele estar exento salvo FORCE ROW LEVEL SECURITY; superusuarios y roles BYPASSRLS quedan fuera de ese control. El propietario puede cambiar la política, por lo que FORCE no lo vuelve un adversario sin privilegios.

| Operación | Filas existentes | Filas resultantes |
|---|---|---|
| SELECT | USING y ACL | No escribe |
| INSERT | No hay fila anterior | WITH CHECK |
| UPDATE | USING, y controles SELECT cuando aplican | WITH CHECK |
| DELETE | USING | No hay nueva fila |
| TRUNCATE | No es una operación fila a fila de RLS | Denegar por ACL a runtime |

Una política permisiva permite la unión de alternativas aplicables (OR); las restrictivas se combinan mediante AND con el conjunto permitido. Hace falta al menos una permisiva que permita la fila. Añadir una restrictiva sola no crea acceso. Vigilar que una segunda permisiva más amplia no amplíe involuntariamente el ámbito. Los predicados SQL son de lógica ternaria: sólo TRUE autoriza; UNKNOWN por NULL no autoriza. El código del módulo abstrae el caso tenant y un booleano de restricción; no pretende replicar SQL NULL ni combinaciones de comandos PostgreSQL.

Ejemplo conceptual en el complemento SQL: lab_a tiene política de documento con tenant='A'; lab_b tenant='B'. Ambas incluyen USING y WITH CHECK. El rol de aula tiene SELECT, INSERT, UPDATE sólo título/estado/versión. Así se comprueba tanto la lectura como el intento de modificación y la imposibilidad de crear registro con tenant ajeno. No conceder permiso sobre columna tenant reduce superficie; no reemplaza WITH CHECK, que cubre nuevos registros.

## Límites importantes

RLS no gobierna todas las vías de exposición: FK y unicidad ignoran seguridad de fila para mantener integridad; por eso los errores de existencia requieren cuidado y las unicidades de negocio deben acotarse a tenant cuando corresponda. Backups, replicación, extensiones, owner y superuser necesitan controles propios. Funciones SECURITY DEFINER, vistas normales y tablas materializadas pueden tener contexto de seguridad distinto; revisar su ejecución. Las consultas a particiones directamente necesitan ACL y evaluación particular; probar a través de la tabla padre y verificar que runtime no tenga grants indebidos directos. El estado row_security=off no es un bypass universal: puede provocar error si una política filtraría resultados (útil para evitar dumps incompletos).

La prueba de aula recorre OR permisivo, AND restrictivo, tenant ajeno, ausencia de contexto, cambio de estado y rechazo de cambio de tenant. Lee el laboratorio PostgreSQL para comprobar los mismos invariantes en el motor real. **No uses el modelo Python para declarar RLS de producción comprobada.**

## Referencias

R300, R304, R305; consultar [fuentes primarias y versiones](../../docs/referencias.md).
