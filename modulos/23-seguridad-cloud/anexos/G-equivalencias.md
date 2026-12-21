# Anexo G — Comparación de objetivos y mecanismos entre proveedores

[Índice](../README.md). Conceptos aproximados, no igualdad de semántica, alcance, precio, residencia, garantías ni disponibilidad por región. Consulta la documentación R598–R691 antes de adoptar. Cada servicio tiene controles propios y planos diferentes.

| Objetivo | AWS | Azure | GCP | OCI | VPS tradicional |
|---|---|---|---|---|---|
| Separar administración | Organizations/accounts | Management groups/subscriptions | Organization/folders/projects | Tenancy/compartments | cuentas separadas según proveedor |
| Identidad de workload | IAM role / STS | Managed identity | Service account / WIF | Instance principals / dynamic groups | identidad de aplicación; evitar llaves compartidas |
| Redes virtuales | VPC | VNet | VPC global, subred regional | VCN | red privada si existe |
| Control ingreso/egreso | SG + NACL | NSG | VPC firewall policies | NSG/security list | firewall proveedor + host |
| Servicio privado | VPC endpoints/PrivateLink | Private Endpoint | Private Service Connect | service gateway / private endpoint según servicio | VPN/red privada |
| Objetos | S3 | Blob Storage | Cloud Storage | Object Storage | servicio S3 compatible o filesystem con controles distintos |
| Claves | KMS | Key Vault / Managed HSM | Cloud KMS | Vault/KMS | KMS externo o custodia propia |
| Secretos | Secrets Manager | Key Vault secrets | Secret Manager | Vault secrets | gestor separado con respaldo |
| Auditoría control | CloudTrail | Activity Log | Cloud Audit Logs | Audit | proveedor si existe + logs host |
| Postura | Config / Security Hub | Azure Policy / Defender for Cloud | Security Command Center | Cloud Guard | inventario + evaluación propia |
| HA | AZ/región | Availability zones/región | zona/región | AD/FD según región | múltiples dominios realmente independientes |
| Continuidad | AWS Backup/servicio | Azure Backup/servicio | Backup and DR/servicio | backups de servicio | copia independiente y ensayo |
| IaC | Terraform + provider | Terraform + provider | Terraform + provider | Terraform + provider | según API del proveedor o configuración declarativa |

## Decisiones mínimas antes de migrar

1. Inventario de datos, dependencia, criticidad y SLA/SLO.
2. Prueba de prohibición de acceso cruzado entre entornos y tenants.
3. Definir identidad de operador, workload, copias y recuperación; verificar permisos efectivos.
4. Análisis de CIDR y flujo, DNS/IPv6, egreso y logs.
5. Gestionar claves, secretos y retención con titulares y vigencia.
6. Restore ensayado y ubicación/custodia de cada copia.
7. Presupuesto, límites y disponibilidad real; no usar costo de VM como costo total.
8. Revisar plan de salida, portabilidad de datos, configuración, contratos y dependencia de clave.
