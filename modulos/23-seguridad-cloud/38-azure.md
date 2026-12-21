# Lección 38 — Azure como caso de referencia: Entra, RBAC, VNet y Key Vault

[Índice](README.md) · [Anterior](37-aws.md) · [Siguiente](39-gcp.md)

Mapa: Microsoft Entra ID gestiona identidades/federación, Azure RBAC asigna roles sobre scopes y Azure Policy controla postura según efecto; management groups/subscriptions/resource groups ordenan recursos; Virtual Network/subnets/NSG, Private Link/Private Endpoint; VM/managed DB, Storage/Blob, Key Vault/managed identities, Azure Monitor/Activity Log y Defender for Cloud según plan. Azure tenant/subscription y tenant de tu aplicación SaaS son conceptos distintos. Aislamiento resource group no equivale a cuenta independiente ni red aislada.

Ejemplo: entorno staging en resource group/subscription autorizada, identidad administrada API con lectura de referencia de secreto/object; no usar client secret permanente si recurso soporta MI. Controla asignación de roles, scope y delegación; PIM puede ofrecer JIT según licencia, approval/MFA; identidades emergency access protegidas. Roles de administración de Azure (control plane) no equivalen a permisos data plane de Key Vault/Storage; verifica acciones y dataActions específicas y modo access policy/RBAC según servicio. Para NSG reglas allow/deny por prioridad, retorno stateful, rutas y Private Endpoint/DNS deben probarse independientemente. Una Policy audit no bloquea por sí sola; distingues deny/remediation según efecto/configuración.

En un SaaS que integra Microsoft 365 o Power Platform, la identidad Entra de la organización no debe convertirse en credencial cloud global. Delegar por identidad de servicio, resource scope y audiencias; las API propias siguen autorizando por tenant. Catálogo Azure CLI sólo consultas de fixture/sintaxis, sin autenticar, factura, recursos o roles reales. El laboratorio JIT no implementa PIM ni prueba Entra.

## Práctica y evidencia

- [Laboratorio 07: acceso_admin](laboratorios/07-acceso_admin.md) · [Código](codigo/acceso_admin.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R605, R609, R625, R649 en el [catálogo de fuentes](../../docs/referencias.md).
