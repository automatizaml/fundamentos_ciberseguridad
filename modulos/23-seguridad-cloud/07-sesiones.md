# Lección 07 — Roles, STS, credenciales temporales y delegación de autoridad

[Índice](README.md) · [Anterior](06-rbac-abac.md) · [Siguiente](08-federacion.md)

Una identidad permanente puede tener acceso largo y claves rotadas manualmente; una sesión temporal tiene expiración y contexto, y conviene que su alcance se derive del rol y política aplicable. En AWS STS emite credenciales temporales para una sesión según operación, trust policy y permisos; Azure managed identities/token y GCP service account impersonation/federation ofrecen mecanismos propios. Trust (quién puede asumir identidad) no es permission (qué puede hacer la identidad asumida). Conceder acceso a rol exige revisar ambos y restricciones de organización.

~~~text
actor autorizado -> trust/identidad -> sesión temporal
                  (issuer, actor, MFA/contexto)
                  -> permisos acotados -> recurso
~~~

El laboratorio crea sólo referencia de sesión ficticia para operator/deploy, aprobación, MFA y TTL máximo 900 segundos, scope deploy-aula. En t=399 con exp=400 permite; exactamente exp=400 deniega. No emite token ni autentica. Rechaza acción ajena aun antes de exp. Credential corta no elimina daño durante ventana; revocación/invalidación puede depender de proveedor y tokens ya emitidos. Ante incidente retira confianza/roles, limita sesiones según mecanismos soportados, preserva evidencia y retest. No copiar credenciales reales a CLI, repo o chat.

Para CI/CD, evita claves de administrador de VPS o cloud persistentes en GitHub. Emite credencial de job mediante federación con trust de repo/ref/environment exactos, permission de registro/despliegue mínimo, y exp corta. Para workload que corre en VM cloud, usa identidad administrada/instancia donde disponible con scope específico, no archivo .env compartido para todos servicios. En VPS sin IAM de workload, adopta secret store o entrega controlada, separación y rotación, sin fingir mismo modelo. No se conecta a STS/IdP.

## Práctica y evidencia

- [Laboratorio 05: delegacion](laboratorios/05-delegacion.md) · [Código](codigo/delegacion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R607, R611, R612 en el [catálogo de fuentes](../../docs/referencias.md).
