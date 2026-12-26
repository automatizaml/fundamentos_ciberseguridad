# 06. Contención: proporcionalidad y límites de autorización

[Índice](README.md) · [Código relacionado](codigo/aprobacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Contención reduce propagación y exposición, puede afectar disponibilidad. No se trata de bloquear todas las IP o detener un VPS sin criterio. Categorías: restringir una función específica, limitar cuenta/sesión afectada, aislar workload comprometido, separar tráfico y preservar evidencia, cambiar ruta a servicio alternativo. En este módulo ninguna acción se ejecuta; son propuestas tabletop. Elegir según impacto, dependencia, evidencia y autoridad. Pérdida de correo puede afectar OTP de Firmatraza; apagar DB de Odoo puede parar operación, sesiones y transacciones. Una acción global puede afectar tenants no relacionados.

El mecanismo propose exige tenant/asset en scope, requester y approver distintos, fecha expiración, dependencias conocidas y rollback. Si fuera scope OUT_OF_SCOPE; autoaprobación NO_APPROVAL; caducidad EXPIRED; sin rollback HOLD; aun todo válido PROPOSAL_ONLY. No valida identidad humana ni ejecuta red. Un botón del dashboard no debe bypassear ACL del cambio. Si se automatiza en futuro (M25 SOAR), implementar autoridad real, triple validación entorno/objetivo/versión, límites de tasa y dedup; no aquí.

Antes de cualquier cambio espontáneo: confirmar activo y propietario, preservar evidencia mínima autorizada, documentar efecto sobre clientes/dependencias, determinar prueba y reversión. Después: verificar reducción del impacto, salud, señal, errores de cliente; si falla, activar plan aprobado. Revisión de alcance no se convierte en permiso genérico. Si contención puede afectar servicios esenciales, dirección, legal y responsables de negocio deben coordinar según normativa aplicable.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con aprobacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
