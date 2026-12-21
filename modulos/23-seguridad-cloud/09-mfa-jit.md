# Lección 09 — MFA, acceso administrativo JIT y break-glass

[Índice](README.md) · [Anterior](08-federacion.md) · [Siguiente](10-topologia.md)

La cuenta principal del proveedor, correo de recuperación, IdP y registro DNS son activos críticos. Usa cuentas nominativas y MFA resistente al phishing cuando la plataforma y organización lo soporten (por ejemplo autenticadores basados en WebAuthn/FIDO); evita compartir credenciales. MFA protege inicio de sesión, no necesariamente sesión robada, recovery inseguro o API token largo. Revisa sesiones activas, recuperación, usuarios históricos, integraciones y permisos en forma periódica. No guardes códigos de recuperación en el mismo servidor/cuenta que se quiere recuperar. Separa al menos custodia y prueba de acceso de emergencia.

JIT concede roles elevados por tarea y ventana, con approval, ticket, MFA, contexto y registro, luego expira/revoca. Azure Entra PIM es una opción según licencia/configuración, otros proveedores ofrecen mecanismos equivalentes con semántica distinta. No usar elevación perpetua. Break-glass sirve cuando IdP/canal normal falla; se diseña con owner, custodia segura y revisión, no como backdoor. No pruebes emergencia cambiando bloqueo en producción. Simula en sandbox: operador autorizado puede deploy por 10 min; expirado rechaza; custodio recupera bajo control y genera evento.

| Actor | Normal | Emergencia |
|---|---|---|
| Dev | PR y dev | sin admin prod |
| Deploy | JIT release aprobado | no dueño de claves |
| Custodio | custodia | recuperación autorizada y auditada |
| Auditor | consulta | revisión posterior |

La práctica acceso_admin retorna ALLOW, DENY o REGISTRAR_EMERGENCIA (obligación pendiente, no realización del log). No autentica ni registra eventos reales. Cuando se sospecha acceso no autorizado, no actuar de manera que destruya evidencia; coordina con dueño de cuenta, proveedor y procedimientos. La disponibilidad administrativa se vuelve parte de continuidad.

## Práctica y evidencia

- [Laboratorio 07: acceso_admin](laboratorios/07-acceso_admin.md) · [Código](codigo/acceso_admin.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R616, R617, R618 en el [catálogo de fuentes](../../docs/referencias.md).
