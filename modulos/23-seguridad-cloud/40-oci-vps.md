# Lección 40 — Oracle Cloud y VPS tradicionales: traducir controles sin confundir servicios

[Índice](README.md) · [Anterior](39-gcp.md) · [Siguiente](41-firma.md)

OCI (Oracle Cloud Infrastructure, no Open Container Initiative del módulo 22): tenancy, compartments, IAM policies, dynamic groups/resource/instance principals según servicio, VCN/subnets/route tables, security lists/NSGs, compute VM, Block Volume, Object Storage, Vault y Audit. El nombre "OCI" requiere contexto. OCI policies usan su lenguaje y reglas; no copiar AWS IAM JSON. Los NSG agrupan interfaces/recursos y security lists se asocian a subnet según semántica; ambos deben combinarse conforme a documentación, reglas stateful/stateless y rutas, sin abrir todo tráfico. Identidad de instancia y dynamic group delimitados por recursos/condiciones; protege qué actor puede cambiar membership.

VPS tradicionales (por ejemplo ofertas Linux con panel, firewall, snapshots y red privada) pueden tener menos abstracciones de IAM/KMS/organization. No extrapolar funcionalidades de un proveedor a otro; si no dispone KMS, usa mecanismos de custodia de claves y cifrado evaluados, backup fuera del dominio, identidad nominativa, MFA en panel y roles/SSH host. Si plan free o prueba auto termina, no confiar única copia de datos; revisa contrato, capacidad, términos y límites vigentes. No recomendar evadir restricciones, cuotas o reglas de proveedor.

Matriz mínima independiente de marcas: cuenta y recuperación; proyecto/owner; rutas/publicación; firewall v4/v6; SSH/overlay; patch host; runtime Compose; secreto/llave; DB/objetos; logs; respaldo/DR; presupuesto/alerta. Si un control no está soportado, documenta limitación, posible compensatorio y dueño; no marcar PASS. El anexo separa consultas de OCI CLI, AWS, Azure y GCP, no se conecta a cuentas. No evalúa la cuenta OCI Free del titular.

## Práctica y evidencia

- [Laboratorio 11: flujos](laboratorios/11-flujos.md) · [Código](codigo/flujos.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R603, R626, R690 en el [catálogo de fuentes](../../docs/referencias.md).
