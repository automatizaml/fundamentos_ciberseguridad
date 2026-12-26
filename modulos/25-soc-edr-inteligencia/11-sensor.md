# Lección 11 — Agentes EDR: arquitectura, enrolamiento, salud y gestión de políticas

[Índice](README.md) · [Anterior](10-endpoint.md) · [Siguiente](12-procesos.md)

## Desarrollo técnico

Agente suele mantener identidad, policy version, estado de conexión y entrega de eventos. El manager registra inventario, asigna política y recibe señales. Enrolamiento debe asociar identificador estable a activo autorizado, owner, tenant y entorno; clones VM pueden duplicar IDs si imagen incluye identidad anterior. Prueba de registro no equivale a cobertura. Las actualizaciones de agente tienen compatibilidad kernel/OS y requisitos de reinicio según producto; no instalar de forma masiva. Validar binario, firma, origen, documentación, versiones y ventana. Políticas versionadas con canary de despliegue, retest y rollback.

Modelo sensor.py evalúa now100 heartbeat98 probe96 límite10 OK; heartbeat99 y probe80 => BLIND; política v1 vs v2 => POLICY_DRIFT. Si reloj futuro, error en vez de healthy. En real heartbeat por fuente y latencia percentil, no asumir todo va bien si UI verde. Distingue sensor que no funciona, fuente inactiva, buffer lleno, parser inválido, permisos, clock drift. No aplicar una política agresiva global a Odoo/SQL; evaluar compatibilidad, CPU/IO, false positives y retención. Control central puede ser autoridad de alto impacto: MFA, RBAC, auditoría, roles separados, acceso temporal y aprobación. Tamper protection según versión y plataforma, no garantía frente a administrador comprometido; no ensayar deshabilitación. Monitor detecta cambios autorizados/no previstos sin extraer credenciales ni desactivar servicios.

## Práctica y evidencia

- [Laboratorio 07: sensor](laboratorios/07-sensor.md) · [Código](codigo/sensor.py)
- [Laboratorio 06: cobertura](laboratorios/06-cobertura.md) · [Código](codigo/cobertura.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R768, R772, R785 en el [catálogo de fuentes](../../docs/referencias.md).
