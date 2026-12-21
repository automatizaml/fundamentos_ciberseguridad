# Lección 05 — IAM: principal, recurso, acción, contexto y decisión efectiva

[Índice](README.md) · [Anterior](04-organizacion.md) · [Siguiente](06-rbac-abac.md)

IAM decide si un principal autenticado puede ejecutar una acción sobre un recurso en un contexto. Principal puede ser persona, grupo, servicio, rol/sesión o identidad federada según plataforma; acción describe operación; recurso identifica objeto; contexto incluye condiciones de tiempo, entorno, identidad, red, etiquetas y otros atributos soportados. Autenticación no implica autorización. La política debe responder por qué cada principal necesita cada acción y cómo detectar excesos. El diseño más seguro suele empezar sin permisos y conceder el mínimo requerido, no administrar todo excepto lo prohibido.

En el modelo cerrado existe una regla Allow(api,Get,doc-a,prod), una frontera boundary de pares acción/recurso y una guardia organizational de acciones. Evalúa coincidencia exacta; deny explícito gana; si límites no incluyen operación, LIMIT_DENY; si no hay allow, IMPLICIT_DENY. Una matriz de 16 combinaciones distingue las fuentes. Es modelo pedagógico, no semántica completa AWS. En AWS políticas identity/resource pueden combinarse, explicit Deny prevalece, SCP/RCP, permissions boundaries y session policies tienen semánticas dependientes de principal, servicio y tipo de acceso. No aplicar la intersección simplificada a grants resource-based dirigidos directamente a usuarios o sesiones. En acceso cross-account generalmente se requiere autorización a ambos lados; KMS y trust roles requieren tratamiento específico.

| Pregunta | Evidencia |
|---|---|
| ¿Quién? | principal efectivo/rol sesión y autenticación |
| ¿Qué? | acción exacta y recurso |
| ¿En qué condiciones? | cuenta, sesión, tags, expiración |
| ¿Por qué? | permisos y limitaciones efectivos |
| ¿Qué negativa? | actor no previsto o recurso ajeno denegado |

En Azure RBAC rol, scope (management group/subscription/resource group/resource) y principal forman asignación; muchos permisos se heredan. GCP IAM binding liga roles y principals a resource con condiciones soportadas y políticas de deny. No traducir JSON AWS a Azure literalmente. Evalúa la documentación de cada API, revisa privilegios implícitos y prueba identidades ficticias sólo en sandbox autorizado. Un allow del control cloud no autoriza un documento de otro tenant en aplicación.

## Práctica y evidencia

- [Laboratorio 04: iam](laboratorios/04-iam.md) · [Código](codigo/iam.py)
- [Laboratorio 03: guardrails](laboratorios/03-guardrails.md) · [Código](codigo/guardrails.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R607, R608, R609 en el [catálogo de fuentes](../../docs/referencias.md).
