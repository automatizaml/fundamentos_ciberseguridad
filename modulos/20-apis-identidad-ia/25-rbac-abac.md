# 20.25 — RBAC, ABAC, ReBAC y separación de deberes

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L02-politica.md) · [Código](codigo/politica.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Tres dimensiones complementarias

RBAC asigna roles y permisos a sujetos; ABAC evalúa atributos de sujeto, recurso, acción y entorno (tenant, estado, clasificación, titularidad, hora/garantía); ReBAC evalúa relaciones (dueño, miembro, compartido con, pertenece a proyecto). En SaaS, rol solo produce exceso: lector con acceso a todos los documentos A puede violar ACL. Relación sola tampoco basta: dueño no siempre puede firmar documento administrado o reabrir estado final. Combina acción/scope, rol, atributos, relación, condiciones de estado; default deny. No confundir ReBAC con almacenar permiso como string del prompt.

Política conceptual: Allow(s,a,r,c) = activo(s) AND mismo_tenant AND a∈scope(s,c) AND rol_permite AND relación_permite AND estado_permite. Si una condición no está definida o falta atributo obligatorio, default deny. Funciones administrativas y excepciones deben ser explícitas, no "si admin permite todo". Separación de deberes (SoD) restringe combinaciones de roles o acciones: quien prepara una aprobación de alto impacto no necesariamente puede aprobarla; decisión puede requerir dos sujetos distintos y prueba de autoridad independiente.

### Matriz

| Sujeto/objeto | A borrador dueño | A firmado dueño | B borrador |
|---|---|---|---|
| u1 lector/editor A | Leer/editar | Leer | Denegar |
| u3 lector A ACL | Leer | Leer con ACL | Denegar |
| u2 lector B | Denegar | Denegar | Leer |
| s1 buscador | No documento directo | No | No |

La matriz de aula tiene 4 sujetos x 3 docs x 2 acciones, 24 subcasos. Política.py usa dataclass de Doc, Principal, scope explícito y estado. Un actor inactivo, scope faltante, rol incompatible o otro tenant falla. En producción PEP (policy enforcement point) aplica decisión; PDP decide con contexto confiable; PIP suministra atributos, PAP administra políticas. No se requiere motor externo para iniciar, pero centralizar reglas y versionar evita divergencias. Si motor remoto no disponible, acciones sensibles default deny con observabilidad. No delegar decisión al cliente ni UI.

**Pregunta:** esconder botón de editar en Next.js es UX, no control. El endpoint sigue aplicando autorización porque cliente puede ser otro consumidor legítimo.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L02-politica.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R379, R381, R417 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
