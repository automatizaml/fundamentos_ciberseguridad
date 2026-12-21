# Lección 06 — RBAC, ABAC, grupos, roles especiales y separación de deberes

[Índice](README.md) · [Anterior](05-iam.md) · [Siguiente](07-sesiones.md)

RBAC asigna permisos a roles y roles a sujetos. ABAC agrega atributos de sujeto, entorno y recurso; en cloud, tags/labels y conditions pueden reducir proliferación de roles, pero no todos servicios y acciones admiten las mismas claves. Si un actor puede modificar la etiqueta que determina su propio acceso, la política ABAC podría ser autorreferente; protege administración de atributos y valida el contexto desde autoridad confiable. Los grupos no son por sí mismos control de separación de funciones: una persona puede acumular roles incompatibles.

Diseña matriz: developer puede escribir fuente dev y generar PR; release builder genera artefacto y publica a repositorio acotado; deploy operator promueve digest aprobado; DB runtime usa roles SQL específicos; backup writer copia a destino independiente sin borrar retención; security auditor consulta evidencia; key custodian administra ciclo de vida sin acceso al dato donde proveedor lo permita. Separa poder de grant IAM, cambio de roles y ability-to-act-as/service account; un permiso para adjuntar identidad a una VM puede indirectamente conferir su autoridad. Documenta tareas no cubiertas y roles de emergencia. No dar rol owner por conveniencia de resolver 403.

Ejemplo fixture: api Get doc-a; worker Get cola; auditor Describe; nadie elimina backup sin proceso aprobador. La capa application tenant no puede confiar en que el principal cloud fue asignado al backend: el mismo backend procesa múltiples clientes. En Firmatraza, IAM autoriza bucket/clave/DB; app autoriza documento, actor y operación; PostgreSQL RLS refuerza frontera. Evita roles globales de recursos para API de negocio.

El oráculo negativo para IAM es decisión denegada, nunca ejecutar una operación destructiva para demostrarlo. Usa evaluador/simulador autorizado donde disponible y cuenta de laboratorio; simulación no prueba acceso efectivo cross-account, condition, recurso o sesión. Registra policy version y revisiones. El modelo usa allow exacto, no wildcards/regex/ARN ni tags.

## Práctica y evidencia

- [Laboratorio 04: iam](laboratorios/04-iam.md) · [Código](codigo/iam.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R607, R609, R610 en el [catálogo de fuentes](../../docs/referencias.md).
