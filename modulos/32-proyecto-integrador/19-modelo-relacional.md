# 19 · Modelo relacional: identidad, tenant y claves compuestas

En un SaaS multitenant, la entidad tenant debe existir en datos, no solo en interfaz. Para cada documento, la clave primaria (tenant,id) delimita pertenencia. Las versiones referencian (tenant,doc); la intención referencia (tenant,doc,version), y actor referencia (tenant,uid). Una clave foránea que sólo apunte a id podría aceptar relaciones cruzadas si la lógica de aplicación comete un error.

~~~mermaid
erDiagram
 TENANTS ||--o{ USERS : contiene
 USERS ||--o{ SESSIONS : inicia
 TENANTS ||--o{ DOCS : posee
 USERS ||--o{ DOCS : owner
 DOCS ||--o{ VERSIONS : mantiene
 VERSIONS ||--o{ INTENTS : vincula
 DOCS ||--o| SUPPRESSIONS : restringe
 TENANTS ||--o{ AUDIT : registra
~~~

La integridad declarativa no asegura propósito ni autorización, pero limita inconsistencia. Roles de DB y RLS completan defensas del modelo. La tabla users tiene identificador global ficticio y tenant; sessions globales requieren consulta por digest porque antes de autenticar no sabemos tenant. Es una frontera global deliberada: en producción, considerar servicio de identidad separado, privilegios específicos y secretos en almacén protegido.

Los campos de versión son enteros positivos, roles y purpose enumerados, deleted es indicador de restricción. No se almacena documento plano: ciphertext, nonce, kid y digest en versiones. El digest permite vincular bytes, pero es dato que puede revelar igualdad/inferencia y no debe divulgarse a quien no tiene permiso. La clave de ciphertext depende de AAD y del keyring.
