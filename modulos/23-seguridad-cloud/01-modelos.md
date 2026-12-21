# Lección 01 — Cloud, VPS, IaaS, PaaS y SaaS: fronteras de responsabilidad

[Índice](README.md) · [Siguiente](02-planos.md)

## Problema

Contratar un VPS no equivale a contratar administración segura del sistema. En IaaS el proveedor suele operar centro de datos, hardware e hipervisor; el cliente administra SO invitado, procesos, parches, configuración de red lógica, aplicaciones, identidades y datos conforme al servicio. En PaaS se delega más operación, pero permisos, configuración, carga, código y datos siguen requiriendo decisiones. En SaaS el proveedor gestiona la aplicación, pero el cliente sigue gobernando usuarios, configuración, clasificación y uso de datos. NIST SP 800-145 distingue modelos de servicio y despliegue; un VPS puede no ofrecer todas las características de cloud medido/elástico. No supongas cumplimiento por etiqueta comercial.

| Control | VPS típico | Servicio gestionado |
|---|---|---|
| Hipervisor/hardware | proveedor | proveedor |
| Kernel invitado | cliente | suele delegarse según servicio |
| Red lógica e IAM | compartido | compartido |
| Aplicación y tenants | cliente | depende del producto |
| Backup/restauración | definir contrato/owner | definir alcance y retest |

El laboratorio asigna seis obligaciones ficticias; backup no está definido deliberadamente y retorna NO_DEFINIDO. En operación no dejes ese vacío: registra dueño ejecutor, dueño de aceptación, frecuencia, evidencia, SLA, exclusión y ruta de recuperación. Incluso si un proveedor anuncia snapshot automático, la consistencia de base de datos, acceso a claves y prueba de restauración deben tener responsable.

Ejemplo: si pierde acceso la cuenta del proveedor y el único backup vive en misma cuenta, una VM endurecida no protege de esa frontera. Si PaaS DB ofrece cifrado y parches automáticos, el cliente sigue siendo responsable de RLS, roles, consultas y reconciliación. El objetivo del módulo es diseñar seguridad por capas, no comprar un producto universal. No accede a tus cuentas ni evalúa sus contratos.

## Práctica y evidencia

- [Laboratorio 01: responsabilidad](laboratorios/01-responsabilidad.md) · [Código](codigo/responsabilidad.py)
- [Laboratorio 02: inventario](laboratorios/02-inventario.md) · [Código](codigo/inventario.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R598, R599, R600 en el [catálogo de fuentes](../../docs/referencias.md).
