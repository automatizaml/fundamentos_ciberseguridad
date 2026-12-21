# 16.07 — Identidad de fila, restricciones e aislamiento en SQLite

[Índice](README.md) · [Laboratorio F](laboratorios/F-repositorio.md)

**Objetivo:** comprobar el aislamiento de selección y actualización de datos con un motor relacional real.

La identidad de un objeto multitenant no es necesariamente su identificador local. En el aula D-1 existe en A y B; son objetos distintos. El modelo relacional usa PRIMARY KEY(tenant,id) y una clave foránea compuesta (tenant,propietario) hacia identidad. Una clave foránea solo sobre propietario no garantizaría que el propietario pertenezca al mismo tenant si las identidades son locales. Las restricciones preservan invariantes aun si alguna operación de negocio cambia.

```mermaid
erDiagram
    TENANT ||--o{ IDENTIDAD : contiene
    IDENTIDAD ||--o{ DOCUMENTO : posee
    IDENTIDAD ||--o{ EVENTO : origina
    TENANT {
      text id PK
    }
    IDENTIDAD {
      text tenant PK
      text id PK
    }
    DOCUMENTO {
      text tenant PK
      text id PK
      text propietario FK
      text estado
      int version
    }
```

El laboratorio habilita PRAGMA foreign_keys=ON por conexión de memoria y verifica las restricciones. SQLite no presume que el lector conoce la configuración: debe comprobarse. No se accede a una base existente ni se crea ningún fichero de DB. CHECK limita estado y versión; NOT NULL evita valores ausentes. SQLite aplica afinidad de tipos, así que un entero representado por texto puede convertirse antes de la comprobación: la aplicación mantiene validación de tipo independiente. No se presenta SQLite como equivalente de PostgreSQL RLS.

## Consulta e identidad

```sql
SELECT id, tenant, propietario, estado, titulo, version
FROM documento
WHERE tenant=? AND id=?;
```

Los placeholders son valores enlazados por DB-API, no sustitución textual de SQL. El nombre de tabla y columnas son constantes del programa. Parametrizar no garantiza aislamiento si falta el predicado de tenant: ambas propiedades son distintas. El repositorio selecciona por ambos; el resultado contiene el recurso para la comprobación de política. En una API real el tenant usado en la consulta debe llegar de contexto autenticado, no de un campo libre de cliente.

## Actualización condicional

El UPDATE incluye tenant, id, estado esperado y versión esperada. Si rowcount es uno, se ha procesado una fila coincidente; si es cero, no se asume éxito. La versión incrementa en cada transición. La operación de aula no crea ni borra filas; el integrador compara todas ordenadas por tenant e id y verifica que cambia exactamente la fila y el contenido previstos. `rowcount==1` no demuestra aislamiento por sí mismo.

Ejemplo: A/D-1 pasa a revisión v2. B/D-1 sigue aprobado v1 con título Informe B. Se prueba la restricción compuesta intentando una asignación ficticia de propietario no perteneciente a A, dentro de la base de memoria; el motor rechaza el cambio. El ensayo no revela datos externos.

En PostgreSQL, RLS, privilegios del rol, propietarios, BYPASSRLS, pool de conexiones y funciones SECURITY DEFINER requerirán controles y pruebas específicos; no trasladar el resultado de SQLite a ese motor. El módulo 18 ampliará la seguridad relacional.

**Consolidación:** explica por qué añadir tenant al WHERE y a la clave foránea resuelve problemas diferentes. Comprueba una lectura de A/D-2 ausente aunque B/D-2 exista.

Referencias: R261–R263.
